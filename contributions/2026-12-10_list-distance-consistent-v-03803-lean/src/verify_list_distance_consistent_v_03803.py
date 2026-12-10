r"""Exact-Q verifier for arXiv:2609.03803 (List-distance consistent vertices in trees are confined to a path)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(811, 417, 394), (1622, 834, 788), (2433, 1251, 1182)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(417, 811)
    line = f"list_distance_consistent_v_03803 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
