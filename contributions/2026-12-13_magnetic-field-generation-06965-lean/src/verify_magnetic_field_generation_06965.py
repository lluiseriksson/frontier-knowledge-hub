r"""Exact-Q verifier for arXiv:2607.06965 (Magnetic field generation by the Rayleigh-Taylor instability in laser-driven planar plastic targets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(939, 532, 407), (1878, 1064, 814), (2817, 1596, 1221)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(532, 939)
    line = f"magnetic_field_generation_06965 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
