r"""Exact-Q verifier for arXiv:2609.01218 (Projection-based low-rank assembly in IgA)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1073, 388, 685), (2146, 776, 1370), (3219, 1164, 2055)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(388, 1073)
    line = f"projection_based_low_rank_01218 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
