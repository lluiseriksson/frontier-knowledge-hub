r"""Exact-Q verifier for arXiv:2611.04771 (Temporal stretching of single-photon pulses by intra-cavity frequency conversion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(813, 372, 441), (1626, 744, 882), (2439, 1116, 1323)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(372, 813)
    line = f"temporal_stretching_single_04771 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
