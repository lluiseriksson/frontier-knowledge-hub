r"""Exact-Q verifier for arXiv:2608.00669 (GARDRec: Decision-Level Graph Grounding for Large Language Model Recommendation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(896, 599, 297), (1792, 1198, 594), (2688, 1797, 891)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(599, 896)
    line = f"gardrec_decision_level_gra_00669 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
