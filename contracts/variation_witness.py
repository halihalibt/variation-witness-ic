# { "Depends": "py-genlayer:1jb45aa8ynh2a9c9xn3b7qqh8sm5q93hwfp7jqmwsfhh8jpz09h6" }
from genlayer import *
import hashlib
import json

SOURCE = "https://www.unicode.org/Public/17.0.0/ucd/StandardizedVariants.txt"
HEADER = "# StandardizedVariants-17.0.0.txt"
SOURCE_SHA256 = "f55100b2fb11d3d75a37b8c1ab752192dbd1c4b12328c5ec6b38e3807c0ca597"


def pack(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def sequence(base, selector):
    if not 0 <= base <= 0x10FFFF or 0xD800 <= base <= 0xDFFF:
        raise ValueError("INVALID_BASE")
    if selector not in (0x180B, 0x180C, 0x180D, 0x180F) and not (
        0xFE00 <= selector <= 0xFE0F or 0xE0100 <= selector <= 0xE01EF
    ):
        raise ValueError("INVALID_SELECTOR")
    return f"{base:04X} {selector:04X}"


def inspect(body, target):
    if not 1 <= len(body) <= 180000:
        raise ValueError("SOURCE_SIZE")
    digest = hashlib.sha256(body).hexdigest()
    if digest != SOURCE_SHA256:
        raise ValueError("SOURCE_DIGEST")
    lines = body.decode("utf-8").splitlines()
    if lines[0] != HEADER or lines[-1].strip() != "# EOF":
        raise ValueError("SOURCE_BOUNDARY")
    matches = []
    keys = set()
    for line in lines:
        data = line.split("#", 1)[0].strip()
        if not data:
            continue
        fields = [field.strip() for field in data.split(";")]
        if len(fields) != 3 or not fields[1]:
            raise ValueError("SOURCE_ROW")
        raw_base, raw_selector = fields[0].split()
        key = sequence(int(raw_base, 16), int(raw_selector, 16))
        position = " ".join(fields[2].split())
        identity = (key, position)
        if identity in keys:
            raise ValueError("DUPLICATE_ROW")
        keys.add(identity)
        if key == target:
            matches.append([" ".join(fields[1].split()), position])
    if len(keys) < 1000:
        raise ValueError("SOURCE_INCOMPLETE")
    return pack({
        "source_sha256": digest,
        "sequence": target,
        "rows": sorted(matches),
        "status": "LISTED" if matches else "UNLISTED",
        "unicode": "17.0.0",
    })


class VariationWitness(gl.Contract):
    witnesses: TreeMap[str, str]

    def __init__(self):
        pass

    @gl.public.write
    def certify(self, base: u32, selector: u32) -> None:
        target = sequence(base, selector)
        if self.witnesses.get(target, ""):
            raise ValueError("ALREADY_CERTIFIED")

        def observe():
            response = gl.nondet.web.get(SOURCE)
            if response.status_code != 200:
                raise ValueError("SOURCE_HTTP")
            return inspect(response.body, target)

        def validator(result):
            if not isinstance(result, gl.vm.Return) or type(result.calldata) is not str:
                return False
            return result.calldata == observe()

        self.witnesses[target] = gl.vm.run_nondet_unsafe(observe, validator)

    @gl.public.view
    def read_witness(self, base: u32, selector: u32) -> str:
        return self.witnesses.get(sequence(base, selector), "")
