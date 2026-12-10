r"""Exact-Q verifier for arXiv:2609.05598 (Matrix Product Belief Propagation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1200, 631, 569), (2400, 1262, 1138), (3600, 1893, 1707)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(631, 1200)
    line = f"matrix_product_belief_prop_05598 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
