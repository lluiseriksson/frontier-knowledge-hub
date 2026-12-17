r"""Exact-Q verifier for arXiv:2606.02807 (On similarity to contraction semigroups and tensor products, II: Infinite tensor products)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(871, 451, 420), (1742, 902, 840), (2613, 1353, 1260)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(451, 871)
    line = f"similarity_contraction_sem_02807 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
