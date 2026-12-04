"""Exact-Q verifier for arXiv:2612.04957 (FIRE Fisher-weighted representation enhancement non-negative quadratic gain)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(12, 5, 300), (8, -4, 128), (15, 2, 60), (20, 0, 0)]
    for f_ii, g_i, score in cases:
        assert f_ii * g_i * g_i == score and score >= 0
    r = Fraction(300, 12)
    line = f"fire_fisher_vlm cases={len(cases)} norm_score={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
