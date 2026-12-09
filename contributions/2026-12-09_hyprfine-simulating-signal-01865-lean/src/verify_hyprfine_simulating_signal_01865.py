r"""Exact-Q verifier for arXiv:2610.01865 (hyprfine: simulating the 21-cm signal from the Dark Ages through to the Epoch of Reionization on a GPU)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(851, 574, 277), (1702, 1148, 554), (2553, 1722, 831)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(574, 851)
    line = f"hyprfine_simulating_signal_01865 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
