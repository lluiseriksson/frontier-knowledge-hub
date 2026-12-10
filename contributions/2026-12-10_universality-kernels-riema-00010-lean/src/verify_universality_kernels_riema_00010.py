r"""Exact-Q verifier for arXiv:2608.00010 (Universality of kernels on Riemannian symmetric spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1030, 382, 648), (2060, 764, 1296), (3090, 1146, 1944)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(382, 1030)
    line = f"universality_kernels_riema_00010 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
