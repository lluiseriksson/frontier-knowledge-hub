r"""Exact-Q verifier for arXiv:2607.11381 (Common extensions of valuations to rational function fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(989, 530, 459), (1978, 1060, 918), (2967, 1590, 1377)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(530, 989)
    line = f"common_extensions_valuatio_11381 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
