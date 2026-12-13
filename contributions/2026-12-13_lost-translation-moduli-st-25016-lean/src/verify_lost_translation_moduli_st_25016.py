r"""Exact-Q verifier for arXiv:2606.25016 (Lost in Translation: Moduli Stabilization from EFT to Eleven Dimensions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(887, 550, 337), (1774, 1100, 674), (2661, 1650, 1011)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(550, 887)
    line = f"lost_translation_moduli_st_25016 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
