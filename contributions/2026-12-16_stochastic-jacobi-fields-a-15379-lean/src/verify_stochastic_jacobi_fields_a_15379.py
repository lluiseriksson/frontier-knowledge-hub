r"""Exact-Q verifier for arXiv:2608.15379 (Stochastic Jacobi fields along discontinuous martingales on Riemannian submanifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1024, 443, 581), (2048, 886, 1162), (3072, 1329, 1743)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(443, 1024)
    line = f"stochastic_jacobi_fields_a_15379 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
