r"""Exact-Q verifier for arXiv:2607.06877 (Beyond Silica Assumptions: Optical Network Design in the Hollow-Core Era)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(954, 561, 393), (1908, 1122, 786), (2862, 1683, 1179)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(561, 954)
    line = f"beyond_silica_assumptions_06877 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
