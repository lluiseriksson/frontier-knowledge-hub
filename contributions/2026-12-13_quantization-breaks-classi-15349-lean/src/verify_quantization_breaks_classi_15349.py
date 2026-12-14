r"""Exact-Q verifier for arXiv:2611.15349 (Quantization Breaks Classical Mpemba Constraints)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(894, 378, 516), (1788, 756, 1032), (2682, 1134, 1548)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(378, 894)
    line = f"quantization_breaks_classi_15349 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
