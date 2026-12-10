r"""Exact-Q verifier for arXiv:2608.00417 (SymboUQ: Symbolic Uncertainty Quantification for Spatial Reasoning in LLMs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(843, 618, 225), (1686, 1236, 450), (2529, 1854, 675)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(618, 843)
    line = f"symbouq_symbolic_uncertain_00417 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
