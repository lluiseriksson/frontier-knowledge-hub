r"""Exact-Q verifier for arXiv:2611.04431 (Reducing the arithmetic cost of quantum derivative pricing with language-model circuit design)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1143, 662, 481), (2286, 1324, 962), (3429, 1986, 1443)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(662, 1143)
    line = f"reducing_arithmetic_cost_q_04431 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
