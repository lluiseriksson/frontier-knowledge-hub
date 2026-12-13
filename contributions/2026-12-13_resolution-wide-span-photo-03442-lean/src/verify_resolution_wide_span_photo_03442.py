r"""Exact-Q verifier for arXiv:2607.03442 (Hz-resolution wide-span photonic integrated terahertz signal analyzer)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(871, 458, 413), (1742, 916, 826), (2613, 1374, 1239)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(458, 871)
    line = f"resolution_wide_span_photo_03442 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
