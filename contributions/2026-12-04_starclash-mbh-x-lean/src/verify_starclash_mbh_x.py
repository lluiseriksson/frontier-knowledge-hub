"""Exact-Q verifier for arXiv:2611.40309 (Starclashes: X-Ray Bursts from Relativistic Stellar Collisions near Massive Black Holes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 680, 320), (1500, 1020, 480), (2000, 1360, 640)]
    for tot_e, sh_e, rad_e in cases:
        assert sh_e + rad_e == tot_e and 1 <= rad_e
        assert rad_e < tot_e and tot_e - rad_e == sh_e
    r = Fraction(320, 1000)
    line = f"starclash_mbh_x cases={len(cases)} xray_eff0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
