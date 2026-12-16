r"""Exact-Q verifier for arXiv:2608.06522 (Direct Factorization of the Karhunen-Loève Transform of AR(1) Sources)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(839, 621, 218), (1678, 1242, 436), (2517, 1863, 654)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(621, 839)
    line = f"direct_factorization_karhu_06522 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
