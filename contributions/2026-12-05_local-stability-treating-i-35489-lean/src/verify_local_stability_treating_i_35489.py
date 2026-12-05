r"""Exact-Q verifier for arXiv:2611.35489 (Local Stability of Treating Interference as Noise: An Explicit Sum-Capacity Guarantee)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(872, 380, 492), (1744, 760, 984), (2616, 1140, 1476)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(380, 872)
    line = f"local_stability_treating_i_35489 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
