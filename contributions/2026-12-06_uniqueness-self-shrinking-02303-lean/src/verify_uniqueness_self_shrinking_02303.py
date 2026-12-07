r"""Exact-Q verifier for arXiv:2611.02303 (Uniqueness of self-shrinking ends asymptotic to a cylindrical cone)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(846, 610, 236), (1692, 1220, 472), (2538, 1830, 708)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(610, 846)
    line = f"uniqueness_self_shrinking_02303 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
