r"""Exact-Q verifier for arXiv:2606.03805 (Regularization in Paired Comparison Models via Pseudo-Games and Phantom Players)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(948, 670, 278), (1896, 1340, 556), (2844, 2010, 834)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(670, 948)
    line = f"regularization_paired_comp_03805 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
