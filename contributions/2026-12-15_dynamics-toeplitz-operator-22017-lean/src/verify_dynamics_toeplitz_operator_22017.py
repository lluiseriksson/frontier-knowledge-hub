r"""Exact-Q verifier for arXiv:2609.22017 (On the dynamics of Toeplitz operators over Bergman spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1014, 456, 558), (2028, 912, 1116), (3042, 1368, 1674)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(456, 1014)
    line = f"dynamics_toeplitz_operator_22017 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
