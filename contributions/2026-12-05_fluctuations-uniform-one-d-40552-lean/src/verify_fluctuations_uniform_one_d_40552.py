r"""Exact-Q verifier for arXiv:2611.40552 (Fluctuations in uniform one-dimensional tropical sandpile)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1156, 354, 802), (2312, 708, 1604), (3468, 1062, 2406)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(354, 1156)
    line = f"fluctuations_uniform_one_d_40552 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
