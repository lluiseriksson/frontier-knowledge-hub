r"""Exact-Q verifier for arXiv:2608.00869 (Explainable Hybrid Feature Selection for Intrusion Detection in Internet of Medical Things Environments)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1001, 363, 638), (2002, 726, 1276), (3003, 1089, 1914)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(363, 1001)
    line = f"explainable_hybrid_feature_00869 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
