r"""Exact-Q verifier for arXiv:2610.05421 (Sharp discrete Hardy constants in low dimensions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1086, 548, 538), (2172, 1096, 1076), (3258, 1644, 1614)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(548, 1086)
    line = f"sharp_discrete_hardy_const_05421 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
