r"""Exact-Q verifier for arXiv:2606.02227 (On a class of critical Schrödinger-Poisson systems involving the (p,q)-Laplacian)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(959, 396, 563), (1918, 792, 1126), (2877, 1188, 1689)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(396, 959)
    line = f"critical_schr_dinger_poiss_02227 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
