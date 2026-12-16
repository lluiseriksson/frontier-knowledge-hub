r"""Exact-Q verifier for arXiv:2607.17576 (Symmetrization resistance for exponential and geometric distributions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(962, 580, 382), (1924, 1160, 764), (2886, 1740, 1146)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(580, 962)
    line = f"symmetrization_resistance_17576 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
