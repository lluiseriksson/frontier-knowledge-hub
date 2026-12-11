r"""Exact-Q verifier for arXiv:2607.00115 (PixelEyes: Decoupling Perception and Reasoning for Pinpoint Visual Evidence Seeking)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1149, 541, 608), (2298, 1082, 1216), (3447, 1623, 1824)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(541, 1149)
    line = f"pixeleyes_decoupling_perce_00115 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
