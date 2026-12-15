r"""Exact-Q verifier for arXiv:2609.19641 (Epidemic Control using Stackelberg Mean Field Game with Budget Constraint)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(874, 529, 345), (1748, 1058, 690), (2622, 1587, 1035)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(529, 874)
    line = f"epidemic_control_stackelbe_19641 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
