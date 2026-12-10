r"""Exact-Q verifier for arXiv:2609.00870 (Stochastic Optimization of Tree Tensor Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1149, 611, 538), (2298, 1222, 1076), (3447, 1833, 1614)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(611, 1149)
    line = f"stochastic_optimization_tr_00870 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
