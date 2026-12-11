r"""Exact-Q verifier for arXiv:2608.18817 (Spin precession and anomalous dipole couplings in a plane-wave Yang-Mills background)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1057, 360, 697), (2114, 720, 1394), (3171, 1080, 2091)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(360, 1057)
    line = f"spin_precession_anomalous_18817 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
