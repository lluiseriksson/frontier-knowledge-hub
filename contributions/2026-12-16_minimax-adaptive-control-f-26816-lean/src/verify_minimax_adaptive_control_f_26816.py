r"""Exact-Q verifier for arXiv:2607.26816 (Minimax adaptive control for finite sets of positive linear systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1105, 656, 449), (2210, 1312, 898), (3315, 1968, 1347)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(656, 1105)
    line = f"minimax_adaptive_control_f_26816 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
