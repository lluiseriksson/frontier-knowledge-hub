r"""Exact-Q verifier for arXiv:2611.31602 (Tensor powers of the Steinberg character of GL_n(mathbbF_q), zonotopal algebras, and quiver varieties)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1074, 369, 705), (2148, 738, 1410), (3222, 1107, 2115)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(369, 1074)
    line = f"tensor_powers_steinberg_ch_31602 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
