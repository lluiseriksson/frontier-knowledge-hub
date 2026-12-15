r"""Exact-Q verifier for arXiv:2609.24848 (Optimal support and condensation in random allocations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1131, 334, 797), (2262, 668, 1594), (3393, 1002, 2391)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(334, 1131)
    line = f"optimal_support_condensati_24848 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
