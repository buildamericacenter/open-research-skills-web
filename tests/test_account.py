import unittest

from werkzeug.security import check_password_hash

import app as app_module


class FakeAccountRepository:
    def __init__(self):
        self.accounts = {}
        self.next_id = 1

    def find_by_email(self, email):
        normalized = email.lower()
        return next((account for account in self.accounts.values() if account["email"] == normalized), None)

    def find_by_id(self, account_id):
        return self.accounts.get(int(account_id))

    def create(self, full_name, email, password_hash):
        account_id = self.next_id
        self.next_id += 1
        self.accounts[account_id] = {
            "account_id": account_id,
            "full_name": full_name,
            "email": email.lower(),
            "password": password_hash,
            "register_tstamp": "2026-07-15 12:00:00",
        }
        return account_id

    def update_profile(self, account_id, full_name, email, password_hash=None):
        account = self.accounts[int(account_id)]
        account["full_name"] = full_name
        account["email"] = email.lower()
        if password_hash:
            account["password"] = password_hash

    def update_password(self, account_id, password_hash):
        self.accounts[int(account_id)]["password"] = password_hash


class AccountPageTests(unittest.TestCase):
    def setUp(self):
        self.original_repository = app_module.account_repository
        self.original_send_reset_email = app_module.send_password_reset_email
        self.repository = FakeAccountRepository()
        self.sent_emails = []
        app_module.account_repository = self.repository
        app_module.send_password_reset_email = lambda recipient, url: self.sent_emails.append((recipient, url))
        app_module.app.config["TESTING"] = True
        self.client = app_module.app.test_client()

    def tearDown(self):
        app_module.account_repository = self.original_repository
        app_module.send_password_reset_email = self.original_send_reset_email

    def test_account_requires_login(self):
        response = self.client.get("/account")

        self.assertEqual(response.status_code, 302)
        self.assertIn("/login?next=/account", response.headers["Location"])

    def test_register_creates_account_and_renders_account_page(self):
        response = self.client.post(
            "/register",
            data={
                "full_name": "Ada Lovelace",
                "email": "ada@example.com",
                "password": "research123",
                "confirm_password": "research123",
            },
            follow_redirects=True,
        )
        body = response.get_data(as_text=True)
        account = self.repository.find_by_email("ada@example.com")

        self.assertEqual(response.status_code, 200)
        self.assertIn("My Account", body)
        self.assertIn("Ada Lovelace", body)
        self.assertIn("ada@example.com", body)
        self.assertIsNotNone(account)
        self.assertNotEqual(account["password"], "research123")
        self.assertTrue(check_password_hash(account["password"], "research123"))

    def test_login_accepts_existing_account(self):
        self.repository.create("Grace Hopper", "grace@example.com", app_module.password_hash("compiler123"))

        response = self.client.post(
            "/login",
            data={"email": "grace@example.com", "password": "compiler123"},
            follow_redirects=True,
        )
        body = response.get_data(as_text=True)

        self.assertEqual(response.status_code, 200)
        self.assertIn("Grace Hopper", body)
        self.assertIn("Profile Settings", body)

    def test_login_rejects_bad_password(self):
        self.repository.create("Grace Hopper", "grace@example.com", app_module.password_hash("compiler123"))

        response = self.client.post(
            "/login",
            data={"email": "grace@example.com", "password": "wrong-password"},
        )
        body = response.get_data(as_text=True)

        self.assertEqual(response.status_code, 401)
        self.assertIn("Invalid email or password.", body)

    def test_update_profile_changes_name_email_and_password(self):
        account_id = self.repository.create("Old Name", "old@example.com", app_module.password_hash("oldpass123"))
        with self.client.session_transaction() as flask_session:
            flask_session["account_id"] = account_id

        response = self.client.post(
            "/account/profile",
            data={
                "full_name": "New Name",
                "email": "new@example.com",
                "password": "newpass123",
                "confirm_password": "newpass123",
            },
            follow_redirects=True,
        )
        body = response.get_data(as_text=True)
        account = self.repository.find_by_id(account_id)

        self.assertEqual(response.status_code, 200)
        self.assertIn("New Name", body)
        self.assertIn("new@example.com", body)
        self.assertTrue(check_password_hash(account["password"], "newpass123"))

    def test_forgot_password_sends_reset_link_and_resets_password(self):
        account_id = self.repository.create("Grace Hopper", "grace@example.com", app_module.password_hash("oldpass123"))

        response = self.client.post("/forgot-password", data={"email": "grace@example.com"})

        self.assertEqual(response.status_code, 200)
        self.assertIn("password reset link has been sent", response.get_data(as_text=True))
        self.assertEqual(self.sent_emails[0][0], "grace@example.com")
        reset_path = self.sent_emails[0][1].split("http://localhost", 1)[1]

        response = self.client.post(
            reset_path,
            data={"password": "newpass123", "confirm_password": "newpass123"},
            follow_redirects=True,
        )

        self.assertEqual(response.status_code, 200)
        self.assertIn("Password reset successfully", response.get_data(as_text=True))
        self.assertTrue(check_password_hash(self.repository.find_by_id(account_id)["password"], "newpass123"))

    def test_reset_link_cannot_be_reused(self):
        account_id = self.repository.create("Grace Hopper", "grace@example.com", app_module.password_hash("oldpass123"))
        token = app_module.password_reset_token(self.repository.find_by_id(account_id))
        reset_path = f"/reset-password/{token}"
        self.client.post(reset_path, data={"password": "newpass123", "confirm_password": "newpass123"})

        response = self.client.get(reset_path)

        self.assertEqual(response.status_code, 400)
        self.assertIn("invalid or has expired", response.get_data(as_text=True))

    def test_forgot_password_does_not_reveal_unknown_email(self):
        response = self.client.post("/forgot-password", data={"email": "unknown@example.com"})

        self.assertEqual(response.status_code, 200)
        self.assertIn("password reset link has been sent", response.get_data(as_text=True))
        self.assertEqual(self.sent_emails, [])


if __name__ == "__main__":
    unittest.main()
