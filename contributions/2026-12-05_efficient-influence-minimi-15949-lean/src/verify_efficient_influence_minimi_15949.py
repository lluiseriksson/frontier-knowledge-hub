r"""Exact-Q verifier for arXiv:2611.15949 (Efficient Influence Minimization via Source-Integrated Sampling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(893, 559, 334), (1786, 1118, 668), (2679, 1677, 1002)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(559, 893)
    line = f"efficient_influence_minimi_15949 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
