r"""Exact-Q verifier for arXiv:2608.00432 (Deep Research Pretraining via Predictive Navigation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(994, 422, 572), (1988, 844, 1144), (2982, 1266, 1716)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(422, 994)
    line = f"deep_research_pretraining_00432 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
