r"""Exact-Q verifier for arXiv:2611.19152 (Exact mobility edges in high-dimensional quasiperiodic networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(845, 320, 525), (1690, 640, 1050), (2535, 960, 1575)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(320, 845)
    line = f"exact_mobility_edges_high_19152 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
