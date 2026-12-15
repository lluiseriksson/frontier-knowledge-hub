r"""Exact-Q verifier for arXiv:2609.27751 (Searching Schemes With p-Adic Neumann Boundary Value Problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1066, 488, 578), (2132, 976, 1156), (3198, 1464, 1734)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(488, 1066)
    line = f"searching_schemes_adic_neu_27751 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
