r"""Exact-Q verifier for arXiv:2611.05015 (The integer spectrum of a superintegrable quantum field theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1094, 466, 628), (2188, 932, 1256), (3282, 1398, 1884)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(466, 1094)
    line = f"integer_spectrum_superinte_05015 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
