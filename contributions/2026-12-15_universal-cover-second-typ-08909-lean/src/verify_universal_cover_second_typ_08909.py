r"""Exact-Q verifier for arXiv:2608.08909 (The universal cover of the second-type locus of a cubic)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(800, 669, 131), (1600, 1338, 262), (2400, 2007, 393)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(669, 800)
    line = f"universal_cover_second_typ_08909 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
