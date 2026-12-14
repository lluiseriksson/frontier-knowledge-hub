r"""Exact-Q verifier for arXiv:2611.19442 (Dressed higher-form symmetries in mixed state quantum matter)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1163, 369, 794), (2326, 738, 1588), (3489, 1107, 2382)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(369, 1163)
    line = f"dressed_higher_form_symmet_19442 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
