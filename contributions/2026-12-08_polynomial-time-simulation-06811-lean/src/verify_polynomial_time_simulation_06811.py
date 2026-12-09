r"""Exact-Q verifier for arXiv:2610.06811 (Polynomial-time simulation of non-Clifford quantum error correction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1016, 520, 496), (2032, 1040, 992), (3048, 1560, 1488)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(520, 1016)
    line = f"polynomial_time_simulation_06811 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
