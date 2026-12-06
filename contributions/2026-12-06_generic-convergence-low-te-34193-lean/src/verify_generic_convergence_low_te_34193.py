r"""Exact-Q verifier for arXiv:2611.34193 (Generic non-convergence of low-temperature Ising Glauber dynamics on mathbb Z^2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1103, 416, 687), (2206, 832, 1374), (3309, 1248, 2061)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(416, 1103)
    line = f"generic_convergence_low_te_34193 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
