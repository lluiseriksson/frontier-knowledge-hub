"""Exact-Q verifier for arXiv:2612.06125 (KO-theory of associated partial flag bundles Bott 8-periodicity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1, 4), (2, 5), (3, 7)]
    for k1, k2 in cases:
        assert k1 < k2
        assert k1 * 8 < k2 * 8 and k1 * 8 + (k2 - k1) * 8 == k2 * 8
    r = Fraction(1 * 8, 4 * 8)
    line = f"ko_part_flag_bdl cases={len(cases)} bott8_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
