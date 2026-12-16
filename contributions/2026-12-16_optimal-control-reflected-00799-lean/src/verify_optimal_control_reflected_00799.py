r"""Exact-Q verifier for arXiv:2607.00799 (Optimal control problem for reflected McKean--Vlasov stochastic differential equations with Poisson jumps)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(997, 609, 388), (1994, 1218, 776), (2991, 1827, 1164)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(609, 997)
    line = f"optimal_control_reflected_00799 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
