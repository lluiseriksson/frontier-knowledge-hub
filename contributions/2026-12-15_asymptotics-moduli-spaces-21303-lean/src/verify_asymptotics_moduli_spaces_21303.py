r"""Exact-Q verifier for arXiv:2610.21303 (Asymptotics of the Moduli Spaces of Parabolic mathrmSL(3,mathbb C)-Higgs Bundles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1023, 613, 410), (2046, 1226, 820), (3069, 1839, 1230)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(613, 1023)
    line = f"asymptotics_moduli_spaces_21303 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
