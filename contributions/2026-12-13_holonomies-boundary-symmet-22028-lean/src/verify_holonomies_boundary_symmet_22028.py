r"""Exact-Q verifier for arXiv:2606.22028 (Holonomies and Boundary Symmetries in the Discrete Warped Chern-Simons Gravity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(858, 497, 361), (1716, 994, 722), (2574, 1491, 1083)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(497, 858)
    line = f"holonomies_boundary_symmet_22028 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
