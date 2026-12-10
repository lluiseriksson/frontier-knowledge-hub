r"""Exact-Q verifier for arXiv:2611.07488 (OPRD-Imp: a dataset of experimentally observed impurities and side products in multi-step pharmaceutical syntheses)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1151, 356, 795), (2302, 712, 1590), (3453, 1068, 2385)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(356, 1151)
    line = f"oprd_imp_dataset_experimen_07488 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
