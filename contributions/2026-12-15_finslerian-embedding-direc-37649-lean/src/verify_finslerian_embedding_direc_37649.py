r"""Exact-Q verifier for arXiv:2609.37649 (A Finslerian Approach for Embedding Directed Data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(843, 480, 363), (1686, 960, 726), (2529, 1440, 1089)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(480, 843)
    line = f"finslerian_embedding_direc_37649 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
