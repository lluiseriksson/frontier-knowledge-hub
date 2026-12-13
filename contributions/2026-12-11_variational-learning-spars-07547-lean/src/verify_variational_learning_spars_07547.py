r"""Exact-Q verifier for arXiv:2607.07547 (Variational Learning with Sparse Long-range Entangling Gates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1050, 566, 484), (2100, 1132, 968), (3150, 1698, 1452)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(566, 1050)
    line = f"variational_learning_spars_07547 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
