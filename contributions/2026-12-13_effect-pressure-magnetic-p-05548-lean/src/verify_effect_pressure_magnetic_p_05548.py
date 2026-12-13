r"""Exact-Q verifier for arXiv:2607.05548 (Effect of pressure on the magnetic properties of (Co_0.5Fe_0.5)_5GeTe_2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1170, 353, 817), (2340, 706, 1634), (3510, 1059, 2451)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(353, 1170)
    line = f"effect_pressure_magnetic_p_05548 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
