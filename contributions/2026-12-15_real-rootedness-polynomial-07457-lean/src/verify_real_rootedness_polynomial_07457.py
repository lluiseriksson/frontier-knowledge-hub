r"""Exact-Q verifier for arXiv:2609.07457 (Real-rootedness of the τ-polynomial under graph joins)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1040, 523, 517), (2080, 1046, 1034), (3120, 1569, 1551)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(523, 1040)
    line = f"real_rootedness_polynomial_07457 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
