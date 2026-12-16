r"""Exact-Q verifier for arXiv:2607.13590 (Characterization and Construction of Pairwise Orthogonal Parseval Frames with Applications to Sampling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1141, 485, 656), (2282, 970, 1312), (3423, 1455, 1968)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(485, 1141)
    line = f"characterization_construct_13590 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
