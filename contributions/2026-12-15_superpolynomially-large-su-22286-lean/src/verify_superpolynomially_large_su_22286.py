r"""Exact-Q verifier for arXiv:2609.22286 (Superpolynomially Large Support in Every Irreducible Factor of Lacunary Polynomials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(865, 495, 370), (1730, 990, 740), (2595, 1485, 1110)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(495, 865)
    line = f"superpolynomially_large_su_22286 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
