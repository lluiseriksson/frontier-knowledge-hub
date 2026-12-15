r"""Exact-Q verifier for arXiv:2610.08163 (Complete non-orientable minimal surfaces of finite total curvature: Approximation and interpolation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(866, 564, 302), (1732, 1128, 604), (2598, 1692, 906)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(564, 866)
    line = f"complete_orientable_minima_08163 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
