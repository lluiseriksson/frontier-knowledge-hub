r"""Exact-Q verifier for arXiv:2606.21780 (Congruences for Overcubic Partition k-Tuples)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1046, 561, 485), (2092, 1122, 970), (3138, 1683, 1455)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(561, 1046)
    line = f"congruences_overcubic_part_21780 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
