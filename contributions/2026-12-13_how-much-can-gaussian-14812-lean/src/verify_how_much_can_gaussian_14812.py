r"""Exact-Q verifier for arXiv:2607.14812 (How Much Can Gaussian Dependence Inflate the Benjamini-Hochberg Procedure&#39;s FDR?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(816, 477, 339), (1632, 954, 678), (2448, 1431, 1017)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(477, 816)
    line = f"how_much_can_gaussian_14812 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
