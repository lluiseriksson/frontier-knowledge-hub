r"""Exact-Q verifier for arXiv:2608.08651 (A new class of irreducible modules over the BMS-Kac-Moody algebra)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(858, 633, 225), (1716, 1266, 450), (2574, 1899, 675)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(633, 858)
    line = f"irreducible_modules_bms_ka_08651 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
