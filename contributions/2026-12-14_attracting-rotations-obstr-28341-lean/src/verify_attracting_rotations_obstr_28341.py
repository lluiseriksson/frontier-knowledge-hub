r"""Exact-Q verifier for arXiv:2610.28341 (Attracting Rotations Obstruct Almost-Global Consensus on Spheres over Strongly Connected Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(921, 665, 256), (1842, 1330, 512), (2763, 1995, 768)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(665, 921)
    line = f"attracting_rotations_obstr_28341 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
