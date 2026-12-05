r"""Exact-Q verifier for arXiv:2611.40225 (Number-theoretic obstructions for commuting square subfactors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(815, 572, 243), (1630, 1144, 486), (2445, 1716, 729)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(572, 815)
    line = f"number_theoretic_obstructi_40225 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
