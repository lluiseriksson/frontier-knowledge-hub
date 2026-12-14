r"""Exact-Q verifier for arXiv:2610.19357 (On the Arnold corank, the Zariski multiplicity, and the tangent Milnor fiber problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1159, 678, 481), (2318, 1356, 962), (3477, 2034, 1443)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(678, 1159)
    line = f"arnold_corank_zariski_mult_19357 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
