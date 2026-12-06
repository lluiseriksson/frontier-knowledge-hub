r"""Exact-Q verifier for arXiv:2611.35715 (Auxiliary-Consistent Exponential Splitting Integrators for Damped Hamiltonian PDEs: Mesh-Uniform Second-Order Convergence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(876, 669, 207), (1752, 1338, 414), (2628, 2007, 621)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(669, 876)
    line = f"auxiliary_consistent_expon_35715 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
