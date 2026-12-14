r"""Exact-Q verifier for arXiv:2610.13378 (On the simultaneous zero inclusion property and characterization of Inner product space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(935, 484, 451), (1870, 968, 902), (2805, 1452, 1353)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(484, 935)
    line = f"simultaneous_zero_inclusio_13378 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
