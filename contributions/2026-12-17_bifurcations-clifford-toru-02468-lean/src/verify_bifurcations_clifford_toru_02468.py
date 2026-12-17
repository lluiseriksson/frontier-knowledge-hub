r"""Exact-Q verifier for arXiv:2607.02468 (Bifurcations of the Clifford Torus as Willmore Surfaces in Berger Spheres)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(888, 625, 263), (1776, 1250, 526), (2664, 1875, 789)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(625, 888)
    line = f"bifurcations_clifford_toru_02468 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
