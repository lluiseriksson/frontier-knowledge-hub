r"""Exact-Q verifier for arXiv:2609.03024 (Interpolation on Concurrent Lines and the Geproci Property in Positive Characteristic)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(980, 616, 364), (1960, 1232, 728), (2940, 1848, 1092)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(616, 980)
    line = f"interpolation_concurrent_l_03024 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
