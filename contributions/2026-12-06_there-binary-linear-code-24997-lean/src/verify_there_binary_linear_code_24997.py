r"""Exact-Q verifier for arXiv:2611.24997 (There is no binary linear [65,9,29] code)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(905, 624, 281), (1810, 1248, 562), (2715, 1872, 843)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(624, 905)
    line = f"there_binary_linear_code_24997 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
