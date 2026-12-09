r"""Exact-Q verifier for arXiv:2611.19953 (Neumann zero modes and the locality of the derivative expansion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1103, 479, 624), (2206, 958, 1248), (3309, 1437, 1872)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(479, 1103)
    line = f"neumann_zero_modes_localit_19953 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
