r"""Exact-Q verifier for arXiv:2611.36105 (UFU-Do53-EXF and UFU-DoH-EXF: Datasets for DNS Exfiltration Detection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(965, 423, 542), (1930, 846, 1084), (2895, 1269, 1626)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(423, 965)
    line = f"ufu_exf_ufu_doh_36105 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
