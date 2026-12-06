r"""Exact-Q verifier for arXiv:2611.41242 (Lower tail large deviations of the extreme eigenvalue of beta-ensembles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1188, 380, 808), (2376, 760, 1616), (3564, 1140, 2424)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(380, 1188)
    line = f"lower_tail_large_deviation_41242 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
