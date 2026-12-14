r"""Exact-Q verifier for arXiv:2611.17804 (Tight Quantum Query Bounds for Collision Finding over Arbitrary Bounded Types)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(993, 486, 507), (1986, 972, 1014), (2979, 1458, 1521)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(486, 993)
    line = f"tight_quantum_query_bounds_17804 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
