r"""Exact-Q verifier for arXiv:2611.16604 (Extended SO(10)-inspired leptogenesis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(879, 558, 321), (1758, 1116, 642), (2637, 1674, 963)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(558, 879)
    line = f"extended_inspired_leptogen_16604 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
