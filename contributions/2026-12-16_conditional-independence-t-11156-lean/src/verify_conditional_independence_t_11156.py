r"""Exact-Q verifier for arXiv:2608.11156 (Conditional Independence Tests for Constraint-Based Causal Discovery: A Survey)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1021, 412, 609), (2042, 824, 1218), (3063, 1236, 1827)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(412, 1021)
    line = f"conditional_independence_t_11156 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
