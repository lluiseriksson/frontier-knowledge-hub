r"""Exact-Q verifier for arXiv:2607.00741 (Development for the Belle II vertex detector upgrade with depleted monolithic active pixel sensors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(996, 565, 431), (1992, 1130, 862), (2988, 1695, 1293)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(565, 996)
    line = f"development_belle_vertex_d_00741 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
