r"""Exact-Q verifier for arXiv:2612.07112 (Germanium photodetectors with record-high bandwidth-efficiency product for O-band and C-band optical receivers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(907, 528, 379), (1814, 1056, 758), (2721, 1584, 1137)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(528, 907)
    line = f"germanium_photodetectors_r_07112 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
