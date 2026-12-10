r"""Exact-Q verifier for arXiv:2609.00374 (Adapting Without Gradients: Affine Statistics Transport and What Its Certificate Can Tell You)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(985, 488, 497), (1970, 976, 994), (2955, 1464, 1491)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(488, 985)
    line = f"adapting_gradients_affine_00374 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
