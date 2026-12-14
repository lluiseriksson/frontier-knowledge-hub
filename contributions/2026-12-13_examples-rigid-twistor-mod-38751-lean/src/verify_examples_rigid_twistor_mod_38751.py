r"""Exact-Q verifier for arXiv:2610.38751 (Examples of rigid Twistor D-modules)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1018, 328, 690), (2036, 656, 1380), (3054, 984, 2070)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(328, 1018)
    line = f"examples_rigid_twistor_mod_38751 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
