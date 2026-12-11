import hashlib
import json
import os
from pathlib import Path
import runpy
import sys
from types import ModuleType, SimpleNamespace
import unittest
from unittest.mock import patch


class Return:
    def __init__(self, calldata):
        self.calldata = calldata


class WitnessTests(unittest.TestCase):
    def setUp(self):
        self.vm = SimpleNamespace(Return=Return)
        self.web = SimpleNamespace()
        api = ModuleType("genlayer")
        api.TreeMap = dict
        api.u32 = int
        api.gl = SimpleNamespace(
            Contract=object, vm=self.vm, nondet=SimpleNamespace(web=self.web),
            public=SimpleNamespace(write=lambda fn: fn, view=lambda fn: fn),
        )
        path = Path(__file__).resolve().parents[1] / "contracts/variation_witness.py"
        with patch.dict(sys.modules, {"genlayer": api}):
            self.module = runpy.run_path(str(path))
        self.contract = self.module["VariationWitness"]()
        self.contract.witnesses = {}
        rows = [f"{base:04X} FE00; synthetic row;" for base in range(0x400, 0x400 + 1000)]
        rows.append("228A FE00; with stroke through bottom members;")
        self.body = ("\n".join([self.module["HEADER"], *rows, "# EOF"]) + "\n").encode()
        self.module["inspect"].__globals__["SOURCE_SHA256"] = hashlib.sha256(self.body).hexdigest()

    def host(self, validator_body):
        bodies = iter([self.body, validator_body])
        self.web.get = lambda _: SimpleNamespace(status_code=200, body=next(bodies))

        def run(lead, check):
            result = lead()
            self.assertFalse(check(object()))
            if not check(Return(result)):
                raise ValueError("NO_CONSENSUS")
            return result

        self.vm.run_nondet_unsafe = run

    def test_membership_absence_and_replay(self):
        self.host(self.body)
        self.contract.certify(0x228A, 0xFE00)
        record = json.loads(self.contract.read_witness(0x228A, 0xFE00))
        self.assertEqual(record["status"], "LISTED")
        self.assertEqual(record["rows"], [["with stroke through bottom members", ""]])
        with self.assertRaisesRegex(ValueError, "ALREADY_CERTIFIED"):
            self.contract.certify(0x228A, 0xFE00)
        self.host(self.body)
        self.contract.certify(0x41, 0xFE00)
        self.assertEqual(json.loads(self.contract.read_witness(0x41, 0xFE00))["status"], "UNLISTED")

    def test_validator_rejects_other_bytes_and_preserves_empty_state(self):
        self.host(self.body.replace(b"synthetic", b"other", 1))
        with self.assertRaisesRegex(ValueError, "SOURCE_DIGEST"):
            self.contract.certify(0x228A, 0xFE00)
        self.assertEqual(self.contract.read_witness(0x228A, 0xFE00), "")

    def test_invalid_scalar_and_selector(self):
        for base, selector in [(0xD800, 0xFE00), (0x228A, 0xFE20)]:
            with self.assertRaises(ValueError):
                self.contract.certify(base, selector)


if __name__ == "__main__":
    fixture = os.environ.get("UCD_VARIANTS_FILE")
    if fixture:
        # Keep the shipped digest intact for a check against the full official file.
        path = Path(__file__).resolve().parents[1] / "contracts/variation_witness.py"
        api = ModuleType("genlayer")
        api.TreeMap = dict
        api.u32 = int
        api.gl = SimpleNamespace(
            Contract=object, public=SimpleNamespace(write=lambda fn: fn, view=lambda fn: fn)
        )
        with patch.dict(sys.modules, {"genlayer": api}):
            inspect_fixture = runpy.run_path(str(path))["inspect"]
        result = json.loads(inspect_fixture(Path(fixture).read_bytes(), "228A FE00"))
        if result["status"] != "LISTED":
            raise AssertionError("Expected registered sequence absent")
        print("Official Unicode snapshot passed parser and pinned digest check.")
    unittest.main()
