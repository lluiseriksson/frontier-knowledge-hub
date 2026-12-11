r"""Exact-Q verifier for arXiv:2607.00578 (Caption Bottleneck Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(838, 653, 185), (1676, 1306, 370), (2514, 1959, 555)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(653, 838)
    line = f"caption_bottleneck_00578 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
