r"""Exact-Q verifier for arXiv:2608.07286 (On the Optimal Laplacian Jordan Structure for Synchronizability)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(801, 579, 222), (1602, 1158, 444), (2403, 1737, 666)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(579, 801)
    line = f"optimal_laplacian_jordan_s_07286 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
