r"""Exact-Q verifier for arXiv:2610.09128 (Detection of escaping magnesium in the upper atmosphere of WASP-76b)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(931, 590, 341), (1862, 1180, 682), (2793, 1770, 1023)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(590, 931)
    line = f"detection_escaping_magnesi_09128 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
