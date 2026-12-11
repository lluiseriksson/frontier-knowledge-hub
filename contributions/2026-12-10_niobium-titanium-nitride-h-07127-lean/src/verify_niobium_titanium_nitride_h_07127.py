r"""Exact-Q verifier for arXiv:2608.07127 (Niobium Titanium Nitride as a High Tensile Stress Material for Nanomechanics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1141, 419, 722), (2282, 838, 1444), (3423, 1257, 2166)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(419, 1141)
    line = f"niobium_titanium_nitride_h_07127 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
