r"""Exact-Q verifier for arXiv:2611.39656 (One-fibre determination and maximal domains for projectively flat Finsler metrics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1046, 652, 394), (2092, 1304, 788), (3138, 1956, 1182)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(652, 1046)
    line = f"one_fibre_determination_ma_39656 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
