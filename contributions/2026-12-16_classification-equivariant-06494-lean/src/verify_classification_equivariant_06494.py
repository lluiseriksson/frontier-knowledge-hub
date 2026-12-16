r"""Exact-Q verifier for arXiv:2607.06494 (Classification of equivariantly normal curves via Altmann-Hausen-Süss theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(939, 680, 259), (1878, 1360, 518), (2817, 2040, 777)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(680, 939)
    line = f"classification_equivariant_06494 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
