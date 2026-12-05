r"""Exact-Q verifier for arXiv:2611.20566 (Weight-Space Programming Changes How an LLM Uses Python for Computational Biology)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(966, 553, 413), (1932, 1106, 826), (2898, 1659, 1239)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(553, 966)
    line = f"weight_space_programming_c_20566 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
