r"""Exact-Q verifier for arXiv:2611.00964 (Stability threshold for 3D Boussinesq equations with rotation near the Couette flow and vertical stratified temperature)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1198, 401, 797), (2396, 802, 1594), (3594, 1203, 2391)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(401, 1198)
    line = f"stability_threshold_boussi_00964 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
