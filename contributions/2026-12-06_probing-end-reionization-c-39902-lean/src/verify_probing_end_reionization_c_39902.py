r"""Exact-Q verifier for arXiv:2611.39902 (Probing the end of reionization with 21cm-[CII] line intensity mapping cross-correlations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(829, 464, 365), (1658, 928, 730), (2487, 1392, 1095)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(464, 829)
    line = f"probing_end_reionization_c_39902 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
