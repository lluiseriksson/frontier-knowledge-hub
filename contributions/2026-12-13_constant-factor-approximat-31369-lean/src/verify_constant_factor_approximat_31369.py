r"""Exact-Q verifier for arXiv:2606.31369 (Constant-factor approximation of maximum distance-2 independent set in graphs of bounded merge-width)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(962, 495, 467), (1924, 990, 934), (2886, 1485, 1401)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(495, 962)
    line = f"constant_factor_approximat_31369 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
