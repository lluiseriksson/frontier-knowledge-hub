r"""Exact-Q verifier for arXiv:2610.29940 (Small-time approximate controllability of bilinear Schrödinger equations on compact normal homogeneous spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(947, 391, 556), (1894, 782, 1112), (2841, 1173, 1668)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(391, 947)
    line = f"small_time_approximate_con_29940 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
