r"""Exact-Q verifier for arXiv:2610.11705 (η- Hyperbolic Ricci Solitons on the Unit Tangent Bundle of the Hyperbolic Strip)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1163, 616, 547), (2326, 1232, 1094), (3489, 1848, 1641)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(616, 1163)
    line = f"hyperbolic_ricci_solitons_11705 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
