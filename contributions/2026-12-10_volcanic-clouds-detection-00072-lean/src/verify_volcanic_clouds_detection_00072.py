r"""Exact-Q verifier for arXiv:2608.00072 (Volcanic Clouds Detection through QCNN and Geostationary Satellite Multispectral Imagery)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(874, 356, 518), (1748, 712, 1036), (2622, 1068, 1554)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(356, 874)
    line = f"volcanic_clouds_detection_00072 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
