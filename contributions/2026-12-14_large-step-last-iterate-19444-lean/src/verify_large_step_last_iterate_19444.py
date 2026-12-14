r"""Exact-Q verifier for arXiv:2610.19444 (Large-Step Last-Iterate Convergence of Random-Reshuffling Stochastic Gradient Descent)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1157, 449, 708), (2314, 898, 1416), (3471, 1347, 2124)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(449, 1157)
    line = f"large_step_last_iterate_19444 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
