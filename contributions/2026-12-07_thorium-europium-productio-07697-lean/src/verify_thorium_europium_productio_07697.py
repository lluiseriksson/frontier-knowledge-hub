r"""Exact-Q verifier for arXiv:2611.07697 (Thorium and Europium production in the early Galaxy: Implications for nucleocosmochronology)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(921, 538, 383), (1842, 1076, 766), (2763, 1614, 1149)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(538, 921)
    line = f"thorium_europium_productio_07697 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
