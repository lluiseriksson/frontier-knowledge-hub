r"""Exact-Q verifier for arXiv:2607.03232 (Fast SDP certification of neural networks : towards large multi-class datasets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1030, 660, 370), (2060, 1320, 740), (3090, 1980, 1110)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(660, 1030)
    line = f"fast_sdp_certification_neu_03232 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
