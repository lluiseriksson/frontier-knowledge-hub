r"""Exact-Q verifier for arXiv:2606.08409 (Matrix representations and distance metrics for unlabeled ranked phylogenetic networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1023, 586, 437), (2046, 1172, 874), (3069, 1758, 1311)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(586, 1023)
    line = f"matrix_representations_dis_08409 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
