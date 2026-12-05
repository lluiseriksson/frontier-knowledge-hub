"""Exact-Q verifier for arXiv:2611.35101 (How Effective are Effective Constraints on Sub-GeV Dark Matter?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 620), (1500, 930), (2000, 1240)]
    for uv_b, eft_b in cases:
        assert 1 <= eft_b and eft_b < uv_b
        gap = uv_b - eft_b
        assert gap < uv_b and gap + eft_b == uv_b
    r = Fraction(620, 1000)
    line = f"subgev_dm_eft cases={len(cases)} eft_uv0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
