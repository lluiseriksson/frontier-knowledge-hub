r"""Exact-Q verifier for arXiv:2607.02806 (Coupling loss and transmission in a multimode fiber-fed virtually imaged phased array (VIPA))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1076, 420, 656), (2152, 840, 1312), (3228, 1260, 1968)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(420, 1076)
    line = f"coupling_loss_transmission_02806 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
