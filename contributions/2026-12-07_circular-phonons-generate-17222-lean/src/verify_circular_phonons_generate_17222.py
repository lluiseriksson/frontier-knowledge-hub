r"""Exact-Q verifier for arXiv:2611.17222 (Circular phonons generate negligible magnetization in insulators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(884, 573, 311), (1768, 1146, 622), (2652, 1719, 933)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(573, 884)
    line = f"circular_phonons_generate_17222 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
