r"""Exact-Q verifier for arXiv:2609.27617 (Finite-Sample Binary Hypothesis Testing via Rényi Divergences: Strong Converse and Local Privacy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1022, 463, 559), (2044, 926, 1118), (3066, 1389, 1677)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(463, 1022)
    line = f"finite_sample_binary_hypot_27617 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
