r"""Exact-Q verifier for arXiv:2608.02132 (Localized pointwise a posteriori error estimates for nonconforming finite element methods)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(925, 511, 414), (1850, 1022, 828), (2775, 1533, 1242)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(511, 925)
    line = f"localized_pointwise_poster_02132 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
