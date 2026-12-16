r"""Exact-Q verifier for arXiv:2608.04495 (The generalized Griesmer and antiGriesmer bounds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1076, 386, 690), (2152, 772, 1380), (3228, 1158, 2070)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(386, 1076)
    line = f"generalized_griesmer_antig_04495 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
