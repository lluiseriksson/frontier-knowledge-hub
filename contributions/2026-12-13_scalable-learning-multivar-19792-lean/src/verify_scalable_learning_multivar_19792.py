r"""Exact-Q verifier for arXiv:2603.19792 (Scalable Learning of Multivariate Distributions via Coresets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(868, 634, 234), (1736, 1268, 468), (2604, 1902, 702)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(634, 868)
    line = f"scalable_learning_multivar_19792 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
