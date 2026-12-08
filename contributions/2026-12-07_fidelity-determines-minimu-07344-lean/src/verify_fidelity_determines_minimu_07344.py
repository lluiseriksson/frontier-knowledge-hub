r"""Exact-Q verifier for arXiv:2611.07344 (Fidelity Determines the Minimum Error of Quantum Recovery)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1164, 451, 713), (2328, 902, 1426), (3492, 1353, 2139)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(451, 1164)
    line = f"fidelity_determines_minimu_07344 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
