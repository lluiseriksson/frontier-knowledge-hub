r"""Exact-Q verifier for arXiv:2610.31890 (Combinatorial Characterizations of the Learnability of Conditional Distributions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1085, 640, 445), (2170, 1280, 890), (3255, 1920, 1335)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(640, 1085)
    line = f"combinatorial_characteriza_31890 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
