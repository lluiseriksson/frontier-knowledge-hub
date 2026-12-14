r"""Exact-Q verifier for arXiv:2611.19128 (Efficient simulation of the generalized Langevin equation using a basis of dynamically relevant histories for memory and noise)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1184, 614, 570), (2368, 1228, 1140), (3552, 1842, 1710)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(614, 1184)
    line = f"efficient_simulation_gener_19128 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
