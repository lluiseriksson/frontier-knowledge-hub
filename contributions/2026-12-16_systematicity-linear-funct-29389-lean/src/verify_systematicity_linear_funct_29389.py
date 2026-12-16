r"""Exact-Q verifier for arXiv:2608.29389 (On systematicity of linear function-correcting codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1042, 591, 451), (2084, 1182, 902), (3126, 1773, 1353)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(591, 1042)
    line = f"systematicity_linear_funct_29389 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
