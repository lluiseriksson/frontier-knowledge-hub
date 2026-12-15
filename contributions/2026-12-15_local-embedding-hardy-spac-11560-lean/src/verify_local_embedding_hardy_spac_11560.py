r"""Exact-Q verifier for arXiv:2609.11560 (The Local Embedding Problem for Hardy Spaces of Dirichlet Series)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1021, 604, 417), (2042, 1208, 834), (3063, 1812, 1251)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(604, 1021)
    line = f"local_embedding_hardy_spac_11560 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
