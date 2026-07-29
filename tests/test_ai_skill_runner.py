import json
import tempfile
import unittest
from io import BytesIO
from pathlib import Path
from unittest.mock import patch

import app as app_module
import openai_skill_runner


class FakeAccountRepository:
    def find_by_id(self, account_id):
        if int(account_id) == 1:
            return {"account_id": 1, "full_name": "Grant User", "email": "grant@example.com"}
        return None


class AISkillRunnerPageTests(unittest.TestCase):
    def setUp(self):
        self.original_repository = app_module.account_repository
        self.original_result_dir = app_module.RESULT_DIR
        self.temp_dir = tempfile.TemporaryDirectory()
        app_module.account_repository = FakeAccountRepository()
        app_module.RESULT_DIR = Path(self.temp_dir.name)
        app_module.app.config["TESTING"] = True
        self.client = app_module.app.test_client()

    def tearDown(self):
        app_module.account_repository = self.original_repository
        app_module.RESULT_DIR = self.original_result_dir
        self.temp_dir.cleanup()

    def login(self):
        with self.client.session_transaction() as flask_session:
            flask_session["account_id"] = 1

    def test_run_page_requires_login(self):
        response = self.client.get("/skills/run/ss4a-narrative")
        self.assertEqual(response.status_code, 302)
        self.assertIn("/login?next=/skills/run/ss4a-narrative", response.headers["Location"])

    def test_openai_client_uses_required_us_regional_endpoint(self):
        with patch.dict("os.environ", {"OPENAI_BASE_URL": "https://us.api.openai.com/v1"}):
            with patch.object(openai_skill_runner, "OpenAI") as client_class:
                openai_skill_runner.create_openai_client("test-key")

        client_class.assert_called_once_with(
            api_key="test-key",
            base_url="https://us.api.openai.com/v1",
            timeout=150.0,
            max_retries=1,
        )

    def test_enabled_skill_run_is_saved_and_rendered(self):
        self.login()
        fake_result = {
            "output_text": "# Run Summary\nA test grant narrative.",
            "response_id": "resp_test",
            "model": "gpt-5.5",
            "input_tokens": 100,
            "output_tokens": 50,
        }
        with patch.object(app_module, "execute_openai_skill", return_value=fake_result) as execute:
            response = self.client.post(
                "/skills/run/ss4a-narrative",
                data={
                    "user_request": "Draft an SS4A Planning Grant narrative for our city.",
                    "input_files": (BytesIO(b"supporting facts"), "facts.txt"),
                },
                content_type="multipart/form-data",
            )

        self.assertEqual(response.status_code, 302)
        self.assertIn("/skill-runs/", response.headers["Location"])
        execute.assert_called_once()

        result_response = self.client.get(response.headers["Location"])
        result_body = result_response.get_data(as_text=True)
        self.assertEqual(result_response.status_code, 200)
        self.assertIn("A test grant narrative.", result_body)
        self.assertIn("gpt-5.5", result_body)

        run_dirs = list(Path(self.temp_dir.name).iterdir())
        self.assertEqual(len(run_dirs), 1)
        metadata = json.loads((run_dirs[0] / "run.json").read_text())
        self.assertEqual(metadata["account_id"], 1)

    def test_non_enabled_ss4a_skill_cannot_run(self):
        self.login()
        response = self.client.get("/skills/run/ss4a-budget")
        self.assertEqual(response.status_code, 302)
        self.assertTrue(response.headers["Location"].endswith("/library/skills/ss4a-budget"))

    def test_use_skills_lists_two_enabled_ss4a_workflows(self):
        response = self.client.get("/use-skills")
        body = response.get_data(as_text=True)

        self.assertEqual(response.status_code, 200)
        self.assertIn("SS4A Narrative", body)
        self.assertIn("SS4A Application Reviewer", body)
        self.assertNotIn("SS4A Grant Application Skills", body)


if __name__ == "__main__":
    unittest.main()
