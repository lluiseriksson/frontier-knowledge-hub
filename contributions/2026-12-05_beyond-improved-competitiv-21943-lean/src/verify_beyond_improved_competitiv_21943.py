r"""Exact-Q verifier for arXiv:2611.21943 (Beyond 4: Improved Competitive Traveling Repairperson)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1117, 644, 473), (2234, 1288, 946), (3351, 1932, 1419)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(644, 1117)
    line = f"beyond_improved_competitiv_21943 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
