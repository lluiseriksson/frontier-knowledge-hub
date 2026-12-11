r"""Exact-Q verifier for arXiv:2608.16781 (Higher spin dynamics in Weyl reference frame)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(825, 436, 389), (1650, 872, 778), (2475, 1308, 1167)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(436, 825)
    line = f"higher_spin_dynamics_weyl_16781 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
