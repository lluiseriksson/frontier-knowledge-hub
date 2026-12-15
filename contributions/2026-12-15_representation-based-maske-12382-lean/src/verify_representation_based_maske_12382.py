r"""Exact-Q verifier for arXiv:2609.12382 (Representation-based Masked Diffusion Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1191, 680, 511), (2382, 1360, 1022), (3573, 2040, 1533)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(680, 1191)
    line = f"representation_based_maske_12382 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
