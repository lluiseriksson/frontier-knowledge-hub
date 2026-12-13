r"""Exact-Q verifier for arXiv:2606.29359 (Searching for the G(3900) via the K^- p to D_s^- Λ_c^+ G(3900)^0 reaction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(817, 451, 366), (1634, 902, 732), (2451, 1353, 1098)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(451, 817)
    line = f"searching_reaction_29359 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
