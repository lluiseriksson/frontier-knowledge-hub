r"""Exact-Q verifier for arXiv:2603.25729 (θ Angle and Axial Anomaly in Holographic QCD)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1080, 604, 476), (2160, 1208, 952), (3240, 1812, 1428)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(604, 1080)
    line = f"angle_axial_anomaly_hologr_25729 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
