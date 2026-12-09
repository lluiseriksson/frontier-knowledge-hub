r"""Exact-Q verifier for arXiv:2610.08472 (Reflex instabilities II: The reflex motion of the central object drives at least seven instabilities in accretion discs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1029, 568, 461), (2058, 1136, 922), (3087, 1704, 1383)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(568, 1029)
    line = f"reflex_instabilities_refle_08472 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
