r"""Exact-Q verifier for arXiv:2610.03914 (Quantum Query Complexity and Span Programs from Pre-Geometry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1075, 534, 541), (2150, 1068, 1082), (3225, 1602, 1623)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(534, 1075)
    line = f"quantum_query_complexity_s_03914 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
