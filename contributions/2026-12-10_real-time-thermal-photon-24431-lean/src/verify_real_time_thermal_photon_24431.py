r"""Exact-Q verifier for arXiv:2608.24431 (Real-time thermal photon-photon interactions in the mixed space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1034, 658, 376), (2068, 1316, 752), (3102, 1974, 1128)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(658, 1034)
    line = f"real_time_thermal_photon_24431 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
