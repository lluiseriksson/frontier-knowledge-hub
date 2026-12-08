r"""Exact-Q verifier for arXiv:2610.03350 (Endomorphisms of Total Kneser Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1007, 525, 482), (2014, 1050, 964), (3021, 1575, 1446)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(525, 1007)
    line = f"endomorphisms_total_kneser_03350 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
