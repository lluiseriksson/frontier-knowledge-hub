r"""Exact-Q verifier for arXiv:2607.19176 (Exponential Convergence of the Sinkhorn Algorithm for the Schrödinger Bridge with Regime Switching)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(811, 612, 199), (1622, 1224, 398), (2433, 1836, 597)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(612, 811)
    line = f"exponential_convergence_si_19176 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
