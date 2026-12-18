import unittest
from unica_mcp.esse3_adapter import normalize_libretto, normalize_fee_status, SchemaError

class HistoricalAdapterTests(unittest.TestCase):
    def row(self, **kw):
        base = {"adCod":"DEMO-001", "adDes":"Materia dimostrativa",
                "peso":6, "statoDes":"Superato",
                "esito":{"voto":30, "lodeFlg":1, "dataEsa":"01/01/2025"}}
        base.update(kw)
        return base

    def test_completed_exam(self):
        r = normalize_libretto([self.row()])[0]
        self.assertEqual((r["grade"], r["credits"], r["honors"], r["exam_date"]), (30,6,True,"2025-01-01"))

    def test_pending_exam(self):
        r = normalize_libretto([self.row(statoDes="Da sostenere", esito=None)])[0]
        self.assertIsNone(r["grade"])
        self.assertIsNone(r["honors"])
        self.assertIsNone(r["exam_date"])

    def test_missing_fields_fail_closed(self):
        with self.assertRaises(SchemaError):
            normalize_libretto([{"adDes":"Demo"}])

    def test_invalid_grade_or_honors(self):
        for result in [{"voto":31},{"voto":29,"lodeFlg":1}]:
            with self.subTest(result=result), self.assertRaises(SchemaError):
                normalize_libretto([self.row(esito=result)])

    def test_unknown_date_fails(self):
        with self.assertRaises(SchemaError):
            normalize_libretto([self.row(esito={"dataEsa":"tomorrow"})])

    def test_ignores_personal_identifiers(self):
        r = normalize_libretto([self.row(matricola="SYNTHETIC", codFis="SYNTHETIC")])[0]
        self.assertNotIn("matricola",r)
        self.assertNotIn("codFis",r)

    def test_fee_status_no_payment(self):
        r = normalize_fee_status({"importoDovuto":100, "semaforo":"DEMO"})
        self.assertEqual(r["amount_due_reported"],100)
        self.assertFalse(r["is_live"])
        self.assertFalse(r["payment_action_supported"])
        self.assertIsNone(normalize_fee_status({})["amount_due_reported"])

    def test_invalid_fee(self):
        with self.assertRaises(SchemaError):
            normalize_fee_status({"importoDovuto":float("inf")})

if __name__ == "__main__":
    unittest.main()
