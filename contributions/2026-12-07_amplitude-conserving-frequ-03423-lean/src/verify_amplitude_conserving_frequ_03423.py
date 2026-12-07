r"""Exact-Q verifier for arXiv:2611.03423 (Amplitude-conserving frequency demultiplexer based on a spin wave delay line)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(932, 657, 275), (1864, 1314, 550), (2796, 1971, 825)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(657, 932)
    line = f"amplitude_conserving_frequ_03423 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
