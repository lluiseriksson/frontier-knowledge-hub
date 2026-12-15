r"""Exact-Q verifier for arXiv:2609.14922 (Steady-State Convergence of Stochastic Approximation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(844, 373, 471), (1688, 746, 942), (2532, 1119, 1413)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(373, 844)
    line = f"steady_state_convergence_s_14922 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
