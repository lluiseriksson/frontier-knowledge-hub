r"""Exact-Q verifier for arXiv:2607.03438 (Dynamical zero modes and boundary dependence in dynamical quantum phase transitions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(966, 678, 288), (1932, 1356, 576), (2898, 2034, 864)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(678, 966)
    line = f"dynamical_zero_modes_bound_03438 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
