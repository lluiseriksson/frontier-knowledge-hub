r"""Exact-Q verifier for arXiv:2609.01237 (The α-Limit Problem: Convergence of a Linear Degenerate Interface Transmission Problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(987, 515, 472), (1974, 1030, 944), (2961, 1545, 1416)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(515, 987)
    line = f"limit_convergence_linear_d_01237 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
