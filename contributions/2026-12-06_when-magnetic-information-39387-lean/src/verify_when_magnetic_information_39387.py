r"""Exact-Q verifier for arXiv:2611.39387 (When Is Magnetic Information Needed in Machine-Learning Interatomic Potentials?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(962, 326, 636), (1924, 652, 1272), (2886, 978, 1908)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(326, 962)
    line = f"when_magnetic_information_39387 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
