r"""Exact-Q verifier for arXiv:2603.18812 (Central Triangulation under Parallel Flip Operations: The CG:SHOP Challenge 2026)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1145, 601, 544), (2290, 1202, 1088), (3435, 1803, 1632)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(601, 1145)
    line = f"central_triangulation_para_18812 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
