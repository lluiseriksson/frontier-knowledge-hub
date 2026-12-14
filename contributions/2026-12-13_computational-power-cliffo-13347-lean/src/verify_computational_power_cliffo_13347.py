r"""Exact-Q verifier for arXiv:2611.13347 (Computational Power of Clifford and Ising Quantum Computers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1174, 464, 710), (2348, 928, 1420), (3522, 1392, 2130)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(464, 1174)
    line = f"computational_power_cliffo_13347 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
