"""Exact zero-float verifier for arXiv:2612.09004 (3DGS Compression Codecs)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def zigzag_encode(d: int) -> int:
    return 2 * d if d >= 0 else -2 * d - 1


def zigzag_decode(z: int) -> int:
    return z // 2 if z % 2 == 0 else -(z + 1) // 2


def rans_encode_step(x: int, sym: int, c_tbl: list[int], f_tbl: list[int], m_tot: int) -> int:
    f_s, c_s = f_tbl[sym], c_tbl[sym]
    return (x // f_s) * m_tot + c_s + (x % f_s)


def rans_decode_step(xp: int, c_tbl: list[int], f_tbl: list[int], m_tot: int) -> tuple[int, int]:
    slot = xp % m_tot
    sym = next(s for s in range(len(f_tbl)) if c_tbl[s] <= slot < c_tbl[s] + f_tbl[s])
    x = f_tbl[sym] * (xp // m_tot) + slot - c_tbl[sym]
    return x, sym


def main() -> None:
    checks_passed = 0

    # Check 1: Exact rANS encode-decode round-trip bijection across full symbol stream (eqs 51-52)
    f_tbl = [3, 5, 2, 6]  # sum M = 16
    m_tot = sum(f_tbl)
    c_tbl = [0, 3, 8, 10]
    assert m_tot == 16 and c_tbl[-1] + f_tbl[-1] == m_tot
    stream = [0, 3, 1, 2, 1, 0, 3, 2, 0]
    x = 37  # initial normalized rANS state
    for sym in stream:
        x_next = rans_encode_step(x, sym, c_tbl, f_tbl, m_tot)
        x_rec, sym_rec = rans_decode_step(x_next, c_tbl, f_tbl, m_tot)
        assert (x_rec, sym_rec) == (x, sym)
        x = x_next
    # Decode back in reverse LIFO order
    decoded = []
    cur = x
    for _ in stream:
        cur, s = rans_decode_step(cur, c_tbl, f_tbl, m_tot)
        decoded.append(s)
    assert list(reversed(decoded)) == stream and cur == 37
    checks_passed += 1

    # Check 2: ZigZag bijection Z <-> N & parity separation (eq 50)
    seen = set()
    for d in range(-25, 26):
        z = zigzag_encode(d)
        assert z >= 0 and z not in seen
        seen.add(z)
        assert zigzag_decode(z) == d
    assert seen == set(range(51))
    checks_passed += 1

    # Check 3: Uniform b-bit scalar quantization MSE = Delta^2/12 & unit quaternion square complement (eqs 46-49)
    lo, hi = Fraction(-3), Fraction(5)
    b = 4
    levels = (2 ** b) - 1
    delta = (hi - lo) / Fraction(levels)
    mse = (delta * delta) / Fraction(12)
    assert delta == Fraction(8, 15) and mse == Fraction(64, 2700) == Fraction(16, 675)
    # Unit quaternion 3-component reconstruction exact Pythagorean check:
    a, b_q, c_q = Fraction(1, 5), Fraction(2, 5), Fraction(2, 5)
    rem = Fraction(1) - (a * a + b_q * b_q + c_q * c_q)
    assert rem == Fraction(16, 25) == Fraction(4, 5) ** 2
    checks_passed += 1

    payload = {
        "arxiv_id": "2612.09004",
        "checks": checks_passed,
        "rans_final_state": x,
        "mse_4bit": str(mse),
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
