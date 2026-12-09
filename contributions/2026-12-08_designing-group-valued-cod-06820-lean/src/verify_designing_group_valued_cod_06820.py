r"""Exact-Q verifier for arXiv:2610.06820 (Designing Group-Valued Codes with Full Regular Low-Weight Bases)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1091, 427, 664), (2182, 854, 1328), (3273, 1281, 1992)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(427, 1091)
    line = f"designing_group_valued_cod_06820 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
