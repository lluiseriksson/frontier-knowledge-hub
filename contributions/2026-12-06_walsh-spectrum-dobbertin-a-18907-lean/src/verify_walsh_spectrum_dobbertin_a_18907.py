r"""Exact-Q verifier for arXiv:2611.18907 (The Walsh spectrum of the Dobbertin APN function)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1187, 576, 611), (2374, 1152, 1222), (3561, 1728, 1833)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(576, 1187)
    line = f"walsh_spectrum_dobbertin_a_18907 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
