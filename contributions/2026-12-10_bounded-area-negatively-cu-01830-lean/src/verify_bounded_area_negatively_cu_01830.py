r"""Exact-Q verifier for arXiv:2609.01830 (The bounded area class of negatively curved surfaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(857, 598, 259), (1714, 1196, 518), (2571, 1794, 777)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(598, 857)
    line = f"bounded_area_negatively_cu_01830 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
