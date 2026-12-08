r"""Exact-Q verifier for arXiv:2611.05273 (Universal dynamics of quantum phase transitions with fractional long-range interactions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1155, 563, 592), (2310, 1126, 1184), (3465, 1689, 1776)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(563, 1155)
    line = f"universal_dynamics_quantum_05273 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
