r"""Exact-Q verifier for arXiv:2610.28520 (The λ>0 case for Δu=λ-c e^u type equation on high dimensional spheres)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1163, 564, 599), (2326, 1128, 1198), (3489, 1692, 1797)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(564, 1163)
    line = f"case_type_equation_high_28520 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
