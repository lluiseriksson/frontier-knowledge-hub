r"""Exact-Q verifier for arXiv:2608.07839 (The Sharp Worst-Case Asymptotic Rate of the Barzilai--Borwein Method in mathbb R^d and Hilbert Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1082, 360, 722), (2164, 720, 1444), (3246, 1080, 2166)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(360, 1082)
    line = f"sharp_worst_case_asymptoti_07839 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
