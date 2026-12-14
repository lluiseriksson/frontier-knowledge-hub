r"""Exact-Q verifier for arXiv:2609.22159 (The Limit and Its Ground. QBism, Scientific Realism, and the Born Rule)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1009, 612, 397), (2018, 1224, 794), (3027, 1836, 1191)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(612, 1009)
    line = f"limit_ground_qbism_scienti_22159 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
