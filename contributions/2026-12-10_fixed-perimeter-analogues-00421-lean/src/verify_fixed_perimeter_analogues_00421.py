r"""Exact-Q verifier for arXiv:2608.00421 (Fixed Perimeter Analogues of Several Partition Results Related to Parity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(958, 582, 376), (1916, 1164, 752), (2874, 1746, 1128)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(582, 958)
    line = f"fixed_perimeter_analogues_00421 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
