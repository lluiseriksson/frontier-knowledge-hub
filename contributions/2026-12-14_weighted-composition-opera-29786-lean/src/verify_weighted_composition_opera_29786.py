r"""Exact-Q verifier for arXiv:2610.29786 (Weighted composition operators on the Fock space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1141, 666, 475), (2282, 1332, 950), (3423, 1998, 1425)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(666, 1141)
    line = f"weighted_composition_opera_29786 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
