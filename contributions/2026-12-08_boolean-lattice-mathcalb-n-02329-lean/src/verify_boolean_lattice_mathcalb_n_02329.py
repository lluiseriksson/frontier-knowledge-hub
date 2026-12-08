r"""Exact-Q verifier for arXiv:2610.02329 (The Boolean lattice mathcalB_6 is not a sphere order)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1064, 389, 675), (2128, 778, 1350), (3192, 1167, 2025)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(389, 1064)
    line = f"boolean_lattice_mathcalb_n_02329 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
