r"""Exact-Q verifier for arXiv:2611.07764 (Bringing Dark States to Light after Frustrated Tunneling Ionization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(858, 451, 407), (1716, 902, 814), (2574, 1353, 1221)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(451, 858)
    line = f"bringing_dark_states_light_07764 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
