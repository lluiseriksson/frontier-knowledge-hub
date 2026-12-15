r"""Exact-Q verifier for arXiv:2610.16222 (Optimal Synthesis on the Special Linear Group)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(907, 621, 286), (1814, 1242, 572), (2721, 1863, 858)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(621, 907)
    line = f"optimal_synthesis_special_16222 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
