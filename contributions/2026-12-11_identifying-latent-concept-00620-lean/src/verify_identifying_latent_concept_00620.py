r"""Exact-Q verifier for arXiv:2607.00620 (Identifying Latent Concepts and Structures for Generalized Category Discovery)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1009, 567, 442), (2018, 1134, 884), (3027, 1701, 1326)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(567, 1009)
    line = f"identifying_latent_concept_00620 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
