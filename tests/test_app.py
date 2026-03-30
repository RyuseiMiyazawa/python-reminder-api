import unittest

from reminder_api.app import health, reminders_json


class ReminderApiTest(unittest.TestCase):
    def test_health(self) -> None:
        self.assertEqual("ok", health())

    def test_reminders_json(self) -> None:
        self.assertIn("send invoice", reminders_json())


if __name__ == "__main__":
    unittest.main()
