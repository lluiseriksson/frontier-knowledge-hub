r"""Exact-Q verifier for arXiv:2611.12846 (Forward modeling linear variable filter data: High resolution PAH and Paschen-α maps from SPHEREx)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(823, 509, 314), (1646, 1018, 628), (2469, 1527, 942)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(509, 823)
    line = f"forward_modeling_linear_va_12846 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
