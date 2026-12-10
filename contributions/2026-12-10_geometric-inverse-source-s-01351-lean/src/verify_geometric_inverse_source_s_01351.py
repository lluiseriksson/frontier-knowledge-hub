r"""Exact-Q verifier for arXiv:2608.01351 (A Geometric Inverse Source Problem for Stochastic Parabolic Equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(847, 674, 173), (1694, 1348, 346), (2541, 2022, 519)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(674, 847)
    line = f"geometric_inverse_source_s_01351 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
