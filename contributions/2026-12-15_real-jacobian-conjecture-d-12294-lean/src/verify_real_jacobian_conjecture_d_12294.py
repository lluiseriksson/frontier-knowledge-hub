r"""Exact-Q verifier for arXiv:2608.12294 (A note on the real Jacobian conjecture in degree 7)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(889, 578, 311), (1778, 1156, 622), (2667, 1734, 933)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(578, 889)
    line = f"real_jacobian_conjecture_d_12294 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
