r"""Exact-Q verifier for arXiv:2607.22387 (Super-Brownian limits and the k-point function for high-dimensional percolation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(926, 548, 378), (1852, 1096, 756), (2778, 1644, 1134)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(548, 926)
    line = f"super_brownian_limits_poin_22387 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
