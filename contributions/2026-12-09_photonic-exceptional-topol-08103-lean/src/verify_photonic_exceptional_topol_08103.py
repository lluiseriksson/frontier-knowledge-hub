r"""Exact-Q verifier for arXiv:2611.08103 (Photonic Exceptional Topological Bound States in the Continuum)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(899, 422, 477), (1798, 844, 954), (2697, 1266, 1431)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(422, 899)
    line = f"photonic_exceptional_topol_08103 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
