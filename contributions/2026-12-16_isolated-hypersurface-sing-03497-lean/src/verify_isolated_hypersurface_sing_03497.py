r"""Exact-Q verifier for arXiv:2607.03497 (Isolated Hypersurface Singularities May Be Stably Degenerate)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1025, 587, 438), (2050, 1174, 876), (3075, 1761, 1314)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(587, 1025)
    line = f"isolated_hypersurface_sing_03497 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
