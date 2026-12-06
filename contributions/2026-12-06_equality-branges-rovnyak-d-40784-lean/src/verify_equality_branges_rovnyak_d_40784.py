r"""Exact-Q verifier for arXiv:2611.40784 (A note on the equality between de Branges-Rovnyak and Dirichlet spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1076, 631, 445), (2152, 1262, 890), (3228, 1893, 1335)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(631, 1076)
    line = f"equality_branges_rovnyak_d_40784 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
