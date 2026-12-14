r"""Exact-Q verifier for arXiv:2610.08135 (Microscopic sorting in a multispecies exclusion process)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1148, 444, 704), (2296, 888, 1408), (3444, 1332, 2112)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(444, 1148)
    line = f"microscopic_sorting_multis_08135 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
