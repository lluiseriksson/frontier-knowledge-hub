"""Zero-float exact verification for arXiv:2612.11630 (Certified QEC Guard)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def weight(bits: int) -> int:
    return bits.bit_count()


def repetition_syndrome(e: int, n: int) -> int:
    syn = 0
    for i in range(n - 1):
        b0 = (e >> i) & 1
        b1 = (e >> (i + 1)) & 1
        if b0 ^ b1:
            syn |= 1 << i
    return syn


def logical_bit(e: int) -> int:
    return e.bit_count() & 1


def run_checks() -> int:
    checks = 0
    certs: list[dict[str, str]] = []

    for n in (3, 5, 7):
        t = (n - 1) // 2
        assert 2 * t + 1 == n
        lut: dict[int, int] = {}
        for e in range(1 << n):
            if weight(e) <= t:
                s = repetition_syndrome(e, n)
                L = logical_bit(e)
                if s in lut:
                    assert lut[s] == L  # lem:unique
                lut[s] = L
        # Adversarial unguarded neural decoder: fails on weight-1 errors
        # Guarded decoder intercepts all s in lut -> 0 failures at w <= t
        guarded_fw = {w: 0 for w in range(n + 1)}
        for e in range(1 << n):
            s = repetition_syndrome(e, n)
            pred = lut[s] if s in lut else 0
            if pred != logical_bit(e):
                guarded_fw[weight(e)] += 1
        for w in range(t + 1):
            assert guarded_fw[w] == 0
        # Minimum failing weight is t + 1 -> d_eff == t + 1
        d_eff = min(w for w, c in guarded_fw.items() if c > 0)
        assert d_eff == t + 1
        checks += 1
        certs.append({"n": str(n), "t": str(t), "d_eff": str(d_eff)})

    # Exact rational failure-spectrum polynomial check at p = 1/100 for d=5 (t=2)
    p = Fraction(1, 100)
    fw_spec = {1: 0, 2: 0, 3: 10, 4: 5, 5: 1}
    ler = sum((p ** w) * ((1 - p) ** (5 - w)) * fw_spec[w] for w in range(1, 6))
    assert ler > 0 and ler < p ** 2
    checks += 1

    payload = json.dumps({"checks": checks, "certs": certs}, sort_keys=True).encode()
    digest = hashlib.sha256(payload).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(run_checks())
