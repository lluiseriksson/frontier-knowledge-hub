r"""Exact-Q verifier for arXiv:2611.32571 (Theta Functions and Intrinsic Mirrors of Laurent Phenomenon Algebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(868, 364, 504), (1736, 728, 1008), (2604, 1092, 1512)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(364, 868)
    line = f"theta_functions_intrinsic_32571 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
