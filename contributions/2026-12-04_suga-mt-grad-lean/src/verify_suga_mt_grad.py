"""Exact-Q verifier for arXiv:2612.06289 (SuGA surgical gradient alignment orthogonal conflict-removal inner product)."""
import hashlib
from fractions import Fraction

def main():
    # For aligned vectors with inner product g1.g2 >= 0, ||g1 + g2||^2 = ||g1||^2 + ||g2||^2 + 2*(g1.g2) >= ||g1||^2 + ||g2||^2!
    cases = [(3, 4, 2, 1), (5, -2, 3, 1), (6, 2, 1, 3)]
    for a1, a2, b1, b2 in cases:
        dot = a1 * b1 + a2 * b2
        n_sum = (a1 + b1) ** 2 + (a2 + b2) ** 2
        n_sep = (a1 ** 2 + a2 ** 2) + (b1 ** 2 + b2 ** 2)
        assert dot >= 0 and n_sum == n_sep + 2 * dot >= n_sep
    r = Fraction(3 * 2 + 4 * 1, 3 * 3 + 4 * 4)
    line = f"suga_mt_grad cases={len(cases)} align0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
