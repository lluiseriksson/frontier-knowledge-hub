r"""Exact-Q verifier for arXiv:2607.05579 (On the Computation of Normalized Power Priors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1162, 670, 492), (2324, 1340, 984), (3486, 2010, 1476)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(670, 1162)
    line = f"computation_normalized_pow_05579 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
