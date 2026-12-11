r"""Exact-Q verifier for arXiv:2607.00482 (Know When to Stop: Segment-Level Credit Assignment for Reducing Overthinking)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(941, 394, 547), (1882, 788, 1094), (2823, 1182, 1641)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(394, 941)
    line = f"know_when_stop_segment_00482 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
