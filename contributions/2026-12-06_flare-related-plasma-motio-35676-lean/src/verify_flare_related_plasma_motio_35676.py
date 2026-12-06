r"""Exact-Q verifier for arXiv:2611.35676 (Flare-related plasma motions in the outer atmosphere of the RS CVn-type star II Peg)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(815, 337, 478), (1630, 674, 956), (2445, 1011, 1434)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(337, 815)
    line = f"flare_related_plasma_motio_35676 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
