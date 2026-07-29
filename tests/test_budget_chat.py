import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from openpyxl import load_workbook

import app as app_module
from ss4a_budget_chat import (
    BudgetChatTurn,
    BudgetLine,
    binary_context_files,
    budget_chat_instructions,
    chat_history_input,
)


class FakeAccountRepository:
    def find_by_id(self, account_id):
        if int(account_id) == 1:
            return {"account_id": 1, "full_name": "Budget User", "email": "budget@example.com"}
        return None


class BudgetChatTests(unittest.TestCase):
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

    def start_chat(self):
        response = self.client.get("/skills/ss4a-budget/chat")
        self.assertEqual(response.status_code, 302)
        return response.headers["Location"]

    def test_budget_chat_requires_login(self):
        response = self.client.get("/skills/ss4a-budget/chat")
        self.assertEqual(response.status_code, 302)
        self.assertIn("/login?next=/skills/ss4a-budget/chat", response.headers["Location"])

    def test_complete_github_skill_bundle_is_openai_context(self):
        instructions = budget_chat_instructions()
        for expected in (
            "SKILL.md",
            "references/nofo_budget_rules.md",
            "references/template_maps.yml",
            "schemas/budget_line.schema.json",
            "checklists/budget_review_checklist.md",
            "tests/budget_generation_test_cases.md",
            "prompts/generate_complete_budget_from_narrative.md",
        ):
            self.assertIn(f"BEGIN SS4A BUDGET SOURCE: {expected}", instructions)

        binary_names = {path.name for path in binary_context_files()}
        self.assertEqual(
            binary_names,
            {
                "SS4A-FY26-Implementation-Estimated-Budget_Template.xlsx",
                "SS4A-FY26-Planning-Demo-Estimated-Budget_Template.xlsx",
                "Gilbert_completed_planning_demo_budget.xlsx",
                "PawneeCounty_completed_planning_demo_budget.xlsx",
                "prompt.docx",
            },
        )

    def test_chat_history_uses_role_specific_responses_api_content_types(self):
        history = chat_history_input(
            [
                {"role": "assistant", "content": "Which grant type?"},
                {"role": "user", "content": "Planning and Demonstration"},
            ]
        )
        self.assertEqual(history[0]["content"][0]["type"], "output_text")
        self.assertEqual(history[1]["content"][0]["type"], "input_text")

    def test_chat_turn_generates_downloadable_official_workbook(self):
        self.login()
        chat_url = self.start_chat()
        turn = BudgetChatTurn(
            assistant_message="Your budget is ready to generate.",
            grant_type="Planning and Demonstration",
            ready_to_generate=True,
            budget_lines=[
                BudgetLine(
                    activity_category="Action Plan",
                    activity_name="Safety Action Plan",
                    component_name="Consultant services",
                    federal_request=800000,
                    non_federal_match=200000,
                    cost_basis="Consultant proposal",
                )
            ],
        )
        with patch.object(app_module, "process_budget_chat_turn", return_value=turn) as process:
            response = self.client.post(chat_url, data={"message": "Planning grant, $1 million total."})
        self.assertEqual(response.status_code, 200)
        self.assertIn("Your budget is ready to generate.", response.get_data(as_text=True))
        process.assert_called_once()

        generate_response = self.client.post(f"{chat_url}/generate")
        self.assertEqual(generate_response.status_code, 302)
        page = self.client.get(chat_url)
        body = page.get_data(as_text=True)
        self.assertIn("Download Completed Excel Workbook", body)

        chat_id = chat_url.rsplit("/", 1)[-1]
        output_dir = Path(self.temp_dir.name) / "budget-chats" / chat_id / "outputs"
        workbooks = list(output_dir.glob("Completed_*.xlsx"))
        self.assertEqual(len(workbooks), 1)
        workbook = load_workbook(workbooks[0], data_only=False)
        sheet = workbook["TEMPLATE"]
        self.assertEqual(sheet["A6"].value, "Safety Action Plan")
        self.assertEqual(sheet["B7"].value, 800000)
        self.assertEqual(sheet["C7"].value, 200000)
        self.assertEqual(sheet["D7"].value, "=B7+C7")
        workbook.close()

        download = self.client.get(
            f"/budget-chats/{chat_id}/files/{workbooks[0].name}"
        )
        self.assertEqual(download.status_code, 200)
        self.assertIn(
            "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            download.content_type,
        )
        download.close()


if __name__ == "__main__":
    unittest.main()
