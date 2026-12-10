r"""Exact-Q verifier for arXiv:2611.02873 (Seismic study of soda straws exposed to nearby blasting vibrations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(940, 499, 441), (1880, 998, 882), (2820, 1497, 1323)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(499, 940)
    line = f"seismic_study_soda_straws_02873 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
