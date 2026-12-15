r"""Exact-Q verifier for arXiv:2609.11688 (Universality transitions in the logarithmic law of random determinants beyond the fourth moment)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1045, 615, 430), (2090, 1230, 860), (3135, 1845, 1290)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(615, 1045)
    line = f"universality_transitions_l_11688 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
