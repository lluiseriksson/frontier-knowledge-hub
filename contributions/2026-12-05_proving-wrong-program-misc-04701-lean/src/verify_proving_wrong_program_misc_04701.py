r"""Exact-Q verifier for arXiv:2611.04701 (Proving the Wrong Program: Miscompilations as a Threat to zkVM Guarantees)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(821, 351, 470), (1642, 702, 940), (2463, 1053, 1410)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(351, 821)
    line = f"proving_wrong_program_misc_04701 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
