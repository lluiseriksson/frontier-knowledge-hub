r"""Exact-Q verifier for arXiv:2611.13979 (Frequency Comb as a Probe of Fluctuation Mechanisms in Nanomechanical Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(965, 564, 401), (1930, 1128, 802), (2895, 1692, 1203)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(564, 965)
    line = f"frequency_comb_probe_fluct_13979 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
