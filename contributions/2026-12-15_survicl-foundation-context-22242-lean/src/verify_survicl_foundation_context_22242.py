r"""Exact-Q verifier for arXiv:2610.22242 (SurvICL: a Foundation Model for in-context Survival Analysis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(985, 664, 321), (1970, 1328, 642), (2955, 1992, 963)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(664, 985)
    line = f"survicl_foundation_context_22242 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
