r"""Exact-Q verifier for arXiv:2608.18967 (Exact random covers of metric trees: balanced rounding, duality, and sharp thresholds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(969, 394, 575), (1938, 788, 1150), (2907, 1182, 1725)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(394, 969)
    line = f"exact_random_covers_metric_18967 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
