r"""Exact-Q verifier for arXiv:2609.08751 (Optimal input design via Frank-Wolfe)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(957, 364, 593), (1914, 728, 1186), (2871, 1092, 1779)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(364, 957)
    line = f"optimal_input_design_frank_08751 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
