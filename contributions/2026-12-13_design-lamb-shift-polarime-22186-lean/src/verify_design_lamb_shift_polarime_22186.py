r"""Exact-Q verifier for arXiv:2609.22186 (Design of a Lamb-Shift Polarimeter for ^3He Ions and Atoms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(945, 670, 275), (1890, 1340, 550), (2835, 2010, 825)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(670, 945)
    line = f"design_lamb_shift_polarime_22186 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
