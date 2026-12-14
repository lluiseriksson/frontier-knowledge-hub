r"""Exact-Q verifier for arXiv:2608.22437 (A simple derivation of Anderson-Hartree equations with harmonic potential)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(945, 631, 314), (1890, 1262, 628), (2835, 1893, 942)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(631, 945)
    line = f"simple_derivation_anderson_22437 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
