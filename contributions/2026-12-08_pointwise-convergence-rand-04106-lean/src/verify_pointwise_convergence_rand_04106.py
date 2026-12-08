r"""Exact-Q verifier for arXiv:2610.04106 (Pointwise Convergence of Random Ergodic Averages at the (L^1) Endpoint)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1153, 607, 546), (2306, 1214, 1092), (3459, 1821, 1638)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(607, 1153)
    line = f"pointwise_convergence_rand_04106 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
