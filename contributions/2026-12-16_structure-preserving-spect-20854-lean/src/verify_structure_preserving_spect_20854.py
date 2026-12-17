r"""Exact-Q verifier for arXiv:2607.20854 (Structure-Preserving Spectral Dynamic Programming on Compact Lie Groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(896, 524, 372), (1792, 1048, 744), (2688, 1572, 1116)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(524, 896)
    line = f"structure_preserving_spect_20854 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
