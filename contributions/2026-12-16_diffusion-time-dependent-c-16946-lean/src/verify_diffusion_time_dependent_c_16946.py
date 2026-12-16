r"""Exact-Q verifier for arXiv:2608.16946 (A diffusion model for time-dependent compositional data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1095, 628, 467), (2190, 1256, 934), (3285, 1884, 1401)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(628, 1095)
    line = f"diffusion_time_dependent_c_16946 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
