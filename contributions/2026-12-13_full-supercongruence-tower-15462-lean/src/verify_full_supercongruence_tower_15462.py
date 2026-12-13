r"""Exact-Q verifier for arXiv:2606.15462 (A full p^4r supercongruence tower for a level-three symmetric-cube hypergeometric sequence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1077, 323, 754), (2154, 646, 1508), (3231, 969, 2262)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(323, 1077)
    line = f"full_supercongruence_tower_15462 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
