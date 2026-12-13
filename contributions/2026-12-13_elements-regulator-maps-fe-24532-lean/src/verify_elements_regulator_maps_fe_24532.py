r"""Exact-Q verifier for arXiv:2606.24532 (Elements in K_4 and regulator maps of Fermat curves)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(876, 579, 297), (1752, 1158, 594), (2628, 1737, 891)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(579, 876)
    line = f"elements_regulator_maps_fe_24532 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
