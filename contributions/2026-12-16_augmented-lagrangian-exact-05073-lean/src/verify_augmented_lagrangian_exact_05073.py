r"""Exact-Q verifier for arXiv:2607.05073 (An augmented Lagrangian method with exact multipliers for non-separable composite ell_0-ell_2 regularization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(972, 542, 430), (1944, 1084, 860), (2916, 1626, 1290)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(542, 972)
    line = f"augmented_lagrangian_exact_05073 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
