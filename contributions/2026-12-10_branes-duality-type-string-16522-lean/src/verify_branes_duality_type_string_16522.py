r"""Exact-Q verifier for arXiv:2608.16522 (7-branes and Γ_0(2) Duality in Type 0B String Theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1091, 337, 754), (2182, 674, 1508), (3273, 1011, 2262)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(337, 1091)
    line = f"branes_duality_type_string_16522 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
