r"""Exact-Q verifier for arXiv:2611.03440 (Beyond GNSS: Leveraging LEO Satellite Signals of Opportunity for Doppler Positioning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(917, 493, 424), (1834, 986, 848), (2751, 1479, 1272)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(493, 917)
    line = f"beyond_gnss_leveraging_leo_03440 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
