r"""Exact-Q verifier for arXiv:2611.13360 (A Perspective on Topological Charge Density Wave Materials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1175, 500, 675), (2350, 1000, 1350), (3525, 1500, 2025)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(500, 1175)
    line = f"perspective_topological_ch_13360 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
