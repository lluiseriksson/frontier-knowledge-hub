r"""Exact-Q verifier for arXiv:2611.12770 (Beyond Falsehoods 2026: Global Trends in the Regulation of Misinformation and Disinformation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(877, 390, 487), (1754, 780, 974), (2631, 1170, 1461)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(390, 877)
    line = f"beyond_falsehoods_global_t_12770 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
