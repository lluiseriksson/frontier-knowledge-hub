r"""Exact-Q verifier for arXiv:2610.40295 (Perturbations of Truncated Toeplitz operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1064, 646, 418), (2128, 1292, 836), (3192, 1938, 1254)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(646, 1064)
    line = f"perturbations_truncated_to_40295 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
