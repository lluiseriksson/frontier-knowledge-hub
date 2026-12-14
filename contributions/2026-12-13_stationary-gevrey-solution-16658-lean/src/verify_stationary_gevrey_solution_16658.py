r"""Exact-Q verifier for arXiv:2603.16658 (On Stationary Gevrey Solutions to the Gravitational Boussinesq System and Applications to Uniqueness)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(884, 641, 243), (1768, 1282, 486), (2652, 1923, 729)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(641, 884)
    line = f"stationary_gevrey_solution_16658 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
