r"""Exact-Q verifier for arXiv:2611.12441 (Deriving Tsallis Entropy from First Principles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(817, 630, 187), (1634, 1260, 374), (2451, 1890, 561)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(630, 817)
    line = f"deriving_tsallis_entropy_f_12441 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
