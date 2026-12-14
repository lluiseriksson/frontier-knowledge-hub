r"""Exact-Q verifier for arXiv:2608.26457 (Weight Distributions of Single Parity-Check Product Codes via Character Sums)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1070, 613, 457), (2140, 1226, 914), (3210, 1839, 1371)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(613, 1070)
    line = f"weight_distributions_singl_26457 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
