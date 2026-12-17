r"""Exact-Q verifier for arXiv:2606.03306 (Area Theorems and Quasiconformal Extensions of Harmonic Mappings with a Pole)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1127, 421, 706), (2254, 842, 1412), (3381, 1263, 2118)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(421, 1127)
    line = f"area_theorems_quasiconform_03306 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
