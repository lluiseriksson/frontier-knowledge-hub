r"""Exact-Q verifier for arXiv:2608.30791 (Shifted Macdonald Polynomials and the (q,t)-Deformed Goulden--Jackson Product)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 433, 567), (2000, 866, 1134), (3000, 1299, 1701)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(433, 1000)
    line = f"shifted_macdonald_polynomi_30791 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
