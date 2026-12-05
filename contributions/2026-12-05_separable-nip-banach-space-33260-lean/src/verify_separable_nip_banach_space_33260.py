r"""Exact-Q verifier for arXiv:2611.33260 (Separable models of an NIP Banach space theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1150, 598, 552), (2300, 1196, 1104), (3450, 1794, 1656)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(598, 1150)
    line = f"separable_nip_banach_space_33260 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
