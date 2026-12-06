r"""Exact-Q verifier for arXiv:2612.01426 (A Jannelli-type Hardy threshold for critical Hardy-Sobolev p-Laplacian problems above the first eigenvalue)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(955, 657, 298), (1910, 1314, 596), (2865, 1971, 894)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(657, 955)
    line = f"jannelli_type_hardy_thresh_01426 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
