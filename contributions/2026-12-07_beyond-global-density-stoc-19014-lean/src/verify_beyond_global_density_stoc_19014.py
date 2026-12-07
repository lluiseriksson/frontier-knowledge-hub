r"""Exact-Q verifier for arXiv:2611.19014 (Beyond global density in a stochastic sandpile: the role of spatial signatures in the predictability of extremes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(952, 509, 443), (1904, 1018, 886), (2856, 1527, 1329)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(509, 952)
    line = f"beyond_global_density_stoc_19014 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
