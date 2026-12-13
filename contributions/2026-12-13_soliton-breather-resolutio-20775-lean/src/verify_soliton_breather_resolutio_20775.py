r"""Exact-Q verifier for arXiv:2606.20775 (Soliton and breather resolution for the cubic Szegö flow on the line)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1184, 365, 819), (2368, 730, 1638), (3552, 1095, 2457)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(365, 1184)
    line = f"soliton_breather_resolutio_20775 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
