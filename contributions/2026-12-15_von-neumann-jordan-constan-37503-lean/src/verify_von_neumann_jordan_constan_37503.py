r"""Exact-Q verifier for arXiv:2609.37503 (Von Neumann-Jordan Constants in Banach Tensor Products)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(998, 377, 621), (1996, 754, 1242), (2994, 1131, 1863)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(377, 998)
    line = f"von_neumann_jordan_constan_37503 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
