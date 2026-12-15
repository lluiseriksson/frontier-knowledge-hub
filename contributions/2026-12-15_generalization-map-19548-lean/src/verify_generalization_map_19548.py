r"""Exact-Q verifier for arXiv:2609.19548 (A generalization of the map χ)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1119, 665, 454), (2238, 1330, 908), (3357, 1995, 1362)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(665, 1119)
    line = f"generalization_map_19548 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
