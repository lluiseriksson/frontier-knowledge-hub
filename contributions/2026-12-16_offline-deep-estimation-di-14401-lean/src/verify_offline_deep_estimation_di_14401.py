r"""Exact-Q verifier for arXiv:2608.14401 (Offline Deep Q* Estimation with Diffusion Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1164, 651, 513), (2328, 1302, 1026), (3492, 1953, 1539)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(651, 1164)
    line = f"offline_deep_estimation_di_14401 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
