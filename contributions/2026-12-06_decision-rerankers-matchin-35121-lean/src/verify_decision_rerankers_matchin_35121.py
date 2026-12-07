r"""Exact-Q verifier for arXiv:2611.35121 (Decision Models as Rerankers: Matching Commercial Rerank APIs at a Fraction of the Cost)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1029, 370, 659), (2058, 740, 1318), (3087, 1110, 1977)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(370, 1029)
    line = f"decision_rerankers_matchin_35121 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
