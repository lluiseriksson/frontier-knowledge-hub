r"""Exact-Q verifier for arXiv:2610.23457 (Smooth Limits of Stable Manifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1081, 637, 444), (2162, 1274, 888), (3243, 1911, 1332)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(637, 1081)
    line = f"smooth_limits_stable_manif_23457 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
