import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from unica_mcp.server import (search_exams, get_lecture_schedule, get_fee_status,
                              get_libretto, integration_status, list_services)

CSV = """title,start,end,location,course_code,booking_deadline
Idraulica,2027-01-21T09:00:00+01:00,2027-01-21T11:00:00+01:00,Aula A,TEST-01,2027-01-18
Matematica,2027-01-20,2027-01-22,,TEST-02,
Chimica,2027-01-22T23:30:00Z,,,TEST-03,
"""

class SnapshotTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        env = patch.dict(os.environ, {"UNICA_MCP_DATA_DIR": str(self.root), "UNICA_MCP_PRIVATE_DATA": "0"})
        env.start()
        self.addCleanup(env.stop)

    def test_missing_is_not_empty(self):
        self.assertEqual(search_exams("2027-01-01", "2027-01-31")["status"], "not_configured")
        (self.root / "exams.csv").write_text("title,start\n")
        result = search_exams("2027-01-01", "2027-01-31")
        self.assertEqual(result["status"], "ok")
        self.assertEqual(result["events"], [])

    def test_search_and_timezone(self):
        (self.root / "exams.csv").write_text(CSV)
        result = search_exams("2027-01-21", "2027-01-21")
        self.assertEqual([x["title"] for x in result["events"]], ["Matematica", "Idraulica"])
        result = search_exams("2027-01-23", "2027-01-23", "chimica")
        self.assertEqual(result["events"][0]["start"], "2027-01-23T00:30:00+01:00")
        self.assertFalse(result["is_live"])
        self.assertFalse(result["booking_supported"])

    def test_query_and_exclusive_end(self):
        (self.root / "lectures.csv").write_text(CSV)
        self.assertEqual(get_lecture_schedule("2027-01-22", "2027-01-22")["matched"], 0)
        self.assertEqual(get_lecture_schedule("2027-01-21", "2027-01-21", "test-01 aula")["matched"], 1)

    def test_invalid_queries(self):
        for start, end in [("2027-02-01", "2027-01-01"), ("today", "2027-01-01"), ("2026-01-01", "2028-01-01"), ("9999-12-31","9999-12-31")]:
            self.assertEqual(search_exams(start, end)["status"], "invalid_query")

    def test_malformed_calendar_fails_closed(self):
        for payload in ["title,start\nA,2027-01-01T10:00:00", "title,start\nA,not-date",
                        "title,start,unknown\nA,2027-01-01,x", "title,start\nA,2027-01-01,extra"]:
            (self.root / "exams.csv").write_text(payload)
            self.assertEqual(search_exams("2027-01-01", "2027-01-31")["status"], "invalid_format")

    def test_symlink_and_size_rejected(self):
        (self.root / "other").write_text(CSV)
        (self.root / "exams.csv").symlink_to(self.root / "other")
        self.assertEqual(search_exams("2027-01-01", "2027-01-31")["status"], "invalid_file")
        (self.root / "exams.csv").unlink()
        (self.root / "exams.csv").write_bytes(b"x" * 2_000_001)
        self.assertEqual(search_exams("2027-01-01", "2027-01-31")["status"], "invalid_file")

    def test_private_opt_in_and_minimization(self):
        (self.root / "libretto.json").write_text('[{"adCod":"TEST","adDes":"Materia","peso":6,"statoDes":"Superato","esito":{"voto":30,"lodeFlg":1},"matricola":"SECRET"}]')
        self.assertEqual(get_libretto()["status"], "disabled")
        with patch.dict(os.environ, {"UNICA_MCP_PRIVATE_DATA": "1"}):
            result = get_libretto()
            self.assertEqual(result["status"], "ok")
            self.assertEqual(result["data"][0]["grade"], 30)
            self.assertNotIn("SECRET", str(result))
            (self.root / "fees.json").write_text('{"importoDovuto":12.5,"semaforo":"test"}')
            self.assertEqual(get_fee_status()["data"]["amount_due_reported"], 12.5)
            (self.root / "fees.json").write_text('{"importoDovuto":NaN}')
            self.assertEqual(get_fee_status()["status"], "invalid_format")

    def test_status_and_catalog(self):
        (self.root / "lectures.csv").write_text("not parsed")
        info = integration_status()
        self.assertEqual(info["snapshots"]["lectures"]["status"], "file_present_unvalidated")
        self.assertFalse(info["live_private_api"])
        self.assertTrue(list_services("ambiente")["services"])
        self.assertEqual(list_services("xyz999")["services"], [])

if __name__ == "__main__":
    unittest.main()
