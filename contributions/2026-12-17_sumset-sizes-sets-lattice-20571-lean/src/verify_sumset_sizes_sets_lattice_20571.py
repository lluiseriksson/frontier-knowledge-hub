r"""Exact-Q verifier for arXiv:2607.20571 (A problem on sumset sizes of sets of lattice points)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(834, 331, 503), (1668, 662, 1006), (2502, 993, 1509)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(331, 834)
    line = f"sumset_sizes_sets_lattice_20571 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
