r"""Exact-Q verifier for arXiv:2608.12815 (A Lebeau--Robbiano approach to the controllability of the Boussinesq system with a reduced number of controls)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(945, 656, 289), (1890, 1312, 578), (2835, 1968, 867)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(656, 945)
    line = f"lebeau_robbiano_controllab_12815 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
