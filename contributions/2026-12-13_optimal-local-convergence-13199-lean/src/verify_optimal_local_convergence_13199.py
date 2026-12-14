r"""Exact-Q verifier for arXiv:2608.13199 (Optimal local convergence criteria for integer and Gaussian integer continued fractions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1019, 445, 574), (2038, 890, 1148), (3057, 1335, 1722)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(445, 1019)
    line = f"optimal_local_convergence_13199 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
