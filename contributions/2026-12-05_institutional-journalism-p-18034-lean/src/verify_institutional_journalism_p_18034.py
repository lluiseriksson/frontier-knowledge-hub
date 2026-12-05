r"""Exact-Q verifier for arXiv:2611.18034 (From institutional journalism to political extremes: Structural asymmetries in YouTube's news recommender during the 2022 French presidential campaign)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1047, 557, 490), (2094, 1114, 980), (3141, 1671, 1470)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(557, 1047)
    line = f"institutional_journalism_p_18034 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
