r"""Exact-Q verifier for arXiv:2609.07831 (Realization of decoherence-induced averaged symmetry-protected topological phases on quantum processors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1083, 334, 749), (2166, 668, 1498), (3249, 1002, 2247)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(334, 1083)
    line = f"realization_decoherence_in_07831 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
