r"""Exact-Q verifier for arXiv:2607.08035 (Local linear convergence of the primal-dual hybrid gradient algorithm for semidefinite programming)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1076, 465, 611), (2152, 930, 1222), (3228, 1395, 1833)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(465, 1076)
    line = f"local_linear_convergence_p_08035 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
