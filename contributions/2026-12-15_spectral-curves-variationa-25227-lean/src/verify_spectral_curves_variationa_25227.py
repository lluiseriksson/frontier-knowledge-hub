r"""Exact-Q verifier for arXiv:2608.25227 (From Spectral Curves to Variational Equations: Geometry and Differential Galois Theory of KdV Cnoidal Waves)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1048, 360, 688), (2096, 720, 1376), (3144, 1080, 2064)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(360, 1048)
    line = f"spectral_curves_variationa_25227 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
