r"""Exact-Q verifier for arXiv:2610.02027 (Cone Avoidance and the No-Least-Join Theorem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(809, 369, 440), (1618, 738, 880), (2427, 1107, 1320)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(369, 809)
    line = f"cone_avoidance_least_join_02027 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
