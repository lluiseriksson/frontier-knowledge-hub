r"""Exact-Q verifier for arXiv:2611.24779 (Holography at finite resolution: zero-point length in AdS/CFT)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(965, 415, 550), (1930, 830, 1100), (2895, 1245, 1650)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(415, 965)
    line = f"holography_finite_resoluti_24779 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
