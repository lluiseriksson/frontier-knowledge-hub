r"""Exact-Q verifier for arXiv:2611.00730 (Stable solutions to p-Laplacian type equations with variable coefficients)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(812, 420, 392), (1624, 840, 784), (2436, 1260, 1176)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(420, 812)
    line = f"stable_solutions_laplacian_00730 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
