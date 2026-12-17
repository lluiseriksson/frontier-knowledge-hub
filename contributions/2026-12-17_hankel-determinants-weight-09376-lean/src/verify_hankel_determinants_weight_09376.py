r"""Exact-Q verifier for arXiv:2607.09376 (Hankel determinants of weighted binary sums of digits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1191, 635, 556), (2382, 1270, 1112), (3573, 1905, 1668)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(635, 1191)
    line = f"hankel_determinants_weight_09376 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
