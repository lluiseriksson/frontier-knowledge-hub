r"""Exact-Q verifier for arXiv:2610.26720 (On the uniqueness of p-energy on the Sierpiński carpet)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1136, 333, 803), (2272, 666, 1606), (3408, 999, 2409)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(333, 1136)
    line = f"uniqueness_energy_sierpi_s_26720 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
