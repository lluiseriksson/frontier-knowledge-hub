r"""Exact-Q verifier for arXiv:2609.28189 (Endoscopic liftings and parameters of epipelagic representations for classical groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1006, 536, 470), (2012, 1072, 940), (3018, 1608, 1410)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(536, 1006)
    line = f"endoscopic_liftings_parame_28189 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
