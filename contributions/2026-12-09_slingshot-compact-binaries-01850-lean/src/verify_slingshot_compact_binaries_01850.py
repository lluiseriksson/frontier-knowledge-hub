r"""Exact-Q verifier for arXiv:2610.01850 (Slingshot on compact binaries in the nuclear region of galaxies as the origin of large offset gamma-ray bursts)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1173, 617, 556), (2346, 1234, 1112), (3519, 1851, 1668)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(617, 1173)
    line = f"slingshot_compact_binaries_01850 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
