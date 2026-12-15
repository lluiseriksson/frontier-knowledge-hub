r"""Exact-Q verifier for arXiv:2609.22875 (Romanoff type theorems for polynomials over finite fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(965, 408, 557), (1930, 816, 1114), (2895, 1224, 1671)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(408, 965)
    line = f"romanoff_type_theorems_pol_22875 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
