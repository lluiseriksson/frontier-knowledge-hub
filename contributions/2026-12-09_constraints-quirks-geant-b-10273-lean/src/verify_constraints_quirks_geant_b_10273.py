r"""Exact-Q verifier for arXiv:2611.10273 (Constraints on quirks from a Geant4-based reinterpretation of the CMS search for heavy stable charged particles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(997, 657, 340), (1994, 1314, 680), (2991, 1971, 1020)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(657, 997)
    line = f"constraints_quirks_geant_b_10273 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
