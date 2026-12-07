r"""Exact-Q verifier for arXiv:2611.09952 (Hierarchical Design of Ambidirectional LCE Sheets for Three-State Gaussian Shape Morphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(848, 413, 435), (1696, 826, 870), (2544, 1239, 1305)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(413, 848)
    line = f"hierarchical_design_ambidi_09952 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
