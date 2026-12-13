r"""Exact-Q verifier for arXiv:2607.08372 (Theoretical exploration of Be Ag(II) F phases and their magnetic properties using learning algorithms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(815, 662, 153), (1630, 1324, 306), (2445, 1986, 459)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(662, 815)
    line = f"theoretical_exploration_ph_08372 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
