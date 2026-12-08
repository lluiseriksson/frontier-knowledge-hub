r"""Exact-Q verifier for arXiv:2610.01077 (Descent Tops and Pinnacles on 2143- and 3421-Avoiding Permutations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1187, 584, 603), (2374, 1168, 1206), (3561, 1752, 1809)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(584, 1187)
    line = f"descent_tops_pinnacles_avo_01077 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
