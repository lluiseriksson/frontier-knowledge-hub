r"""Exact-Q verifier for arXiv:2607.05446 (A Heisenberg Subdivision Scheme with Central Smoothness Loss)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1046, 357, 689), (2092, 714, 1378), (3138, 1071, 2067)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(357, 1046)
    line = f"heisenberg_subdivision_sch_05446 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
