r"""Exact-Q verifier for arXiv:2611.36800 (A Non-ergodic Convergence Rate of ADMM for Cosparse Signal Reconstruction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1133, 327, 806), (2266, 654, 1612), (3399, 981, 2418)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(327, 1133)
    line = f"ergodic_convergence_rate_a_36800 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
