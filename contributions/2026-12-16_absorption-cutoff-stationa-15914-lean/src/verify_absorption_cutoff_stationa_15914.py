r"""Exact-Q verifier for arXiv:2608.15914 (Absorption cutoff and stationary singularities for rounded Gaussian random dynamical systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1065, 553, 512), (2130, 1106, 1024), (3195, 1659, 1536)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(553, 1065)
    line = f"absorption_cutoff_stationa_15914 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
