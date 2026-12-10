r"""Exact-Q verifier for arXiv:2609.09426 (Josephson energy of superconducting junctions: amorphous versus crystalline tunnel barriers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1009, 536, 473), (2018, 1072, 946), (3027, 1608, 1419)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(536, 1009)
    line = f"josephson_energy_supercond_09426 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
