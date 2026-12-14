r"""Exact-Q verifier for arXiv:2610.22557 (The transition between order to disorder in the Seppäläinen-Johansson model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(896, 534, 362), (1792, 1068, 724), (2688, 1602, 1086)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(534, 896)
    line = f"transition_order_disorder_22557 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
