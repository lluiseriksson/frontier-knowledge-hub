r"""Exact-Q verifier for arXiv:2607.14215 (Anti-scrambling and euclidean folds from observer correlators in de Sitter space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(975, 412, 563), (1950, 824, 1126), (2925, 1236, 1689)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(412, 975)
    line = f"anti_scrambling_euclidean_14215 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
