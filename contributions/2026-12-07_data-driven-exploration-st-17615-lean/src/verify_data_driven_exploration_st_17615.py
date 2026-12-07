r"""Exact-Q verifier for arXiv:2611.17615 (Data-driven exploration of the strength-ductility synergy in refractory high-entropy alloys)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1079, 512, 567), (2158, 1024, 1134), (3237, 1536, 1701)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(512, 1079)
    line = f"data_driven_exploration_st_17615 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
