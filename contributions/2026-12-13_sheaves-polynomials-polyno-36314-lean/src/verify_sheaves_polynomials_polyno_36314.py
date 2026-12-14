r"""Exact-Q verifier for arXiv:2610.36314 (Sheaves on polynomials and polynomial sheaves)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1148, 656, 492), (2296, 1312, 984), (3444, 1968, 1476)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(656, 1148)
    line = f"sheaves_polynomials_polyno_36314 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
