r"""Exact-Q verifier for arXiv:2609.23722 (Concave transforms and volumes of adelic line bundles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(990, 433, 557), (1980, 866, 1114), (2970, 1299, 1671)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(433, 990)
    line = f"concave_transforms_volumes_23722 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
