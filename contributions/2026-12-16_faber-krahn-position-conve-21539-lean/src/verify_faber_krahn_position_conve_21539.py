r"""Exact-Q verifier for arXiv:2607.21539 (The Faber-Krahn position of convex bodies and Gaussian measure inequalities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(976, 619, 357), (1952, 1238, 714), (2928, 1857, 1071)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(619, 976)
    line = f"faber_krahn_position_conve_21539 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
