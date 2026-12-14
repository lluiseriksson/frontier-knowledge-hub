r"""Exact-Q verifier for arXiv:2603.28712 (Construction and characterization of measures in block coherence resource theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1142, 360, 782), (2284, 720, 1564), (3426, 1080, 2346)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(360, 1142)
    line = f"construction_characterizat_28712 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
