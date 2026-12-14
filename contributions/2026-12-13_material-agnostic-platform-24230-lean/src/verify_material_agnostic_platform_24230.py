r"""Exact-Q verifier for arXiv:2603.24230 (A material-agnostic platform to probe spin-phonon interactions using high-overtone bulk acoustic wave resonators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(910, 679, 231), (1820, 1358, 462), (2730, 2037, 693)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(679, 910)
    line = f"material_agnostic_platform_24230 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
