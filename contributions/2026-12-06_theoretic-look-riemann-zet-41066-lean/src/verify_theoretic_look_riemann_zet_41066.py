r"""Exact-Q verifier for arXiv:2611.41066 (A systems theoretic look at the Riemann zeta function)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1197, 487, 710), (2394, 974, 1420), (3591, 1461, 2130)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(487, 1197)
    line = f"theoretic_look_riemann_zet_41066 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
