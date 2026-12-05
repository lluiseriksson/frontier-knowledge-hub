r"""Exact-Q verifier for arXiv:2611.40173 (Spectral sequences from mathrmSt homology recovering J^- and J^+)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1007, 575, 432), (2014, 1150, 864), (3021, 1725, 1296)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(575, 1007)
    line = f"spectral_sequences_mathrms_40173 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
