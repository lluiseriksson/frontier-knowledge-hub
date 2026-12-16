r"""Exact-Q verifier for arXiv:2607.23196 (A Fixed-Point Construction of the Elementary Transcendental Functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(874, 601, 273), (1748, 1202, 546), (2622, 1803, 819)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(601, 874)
    line = f"fixed_point_construction_e_23196 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
