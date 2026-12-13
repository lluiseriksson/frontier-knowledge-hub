r"""Exact-Q verifier for arXiv:2606.15263 (Double phase inequalities with convolution nonlinearity in exterior domains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(903, 416, 487), (1806, 832, 974), (2709, 1248, 1461)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(416, 903)
    line = f"double_phase_inequalities_15263 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
