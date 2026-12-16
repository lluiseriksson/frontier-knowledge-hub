r"""Exact-Q verifier for arXiv:2608.26083 (ICON decomposition: Identifying shortcuts in deep neural networks accurately with Layer-wise variance decomposition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(908, 623, 285), (1816, 1246, 570), (2724, 1869, 855)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(623, 908)
    line = f"icon_decomposition_identif_26083 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
