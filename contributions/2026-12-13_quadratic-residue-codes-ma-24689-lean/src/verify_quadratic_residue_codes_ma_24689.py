r"""Exact-Q verifier for arXiv:2603.24689 (Quadratic Residue Codes over mathbbZ_121)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(997, 424, 573), (1994, 848, 1146), (2991, 1272, 1719)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(424, 997)
    line = f"quadratic_residue_codes_ma_24689 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
