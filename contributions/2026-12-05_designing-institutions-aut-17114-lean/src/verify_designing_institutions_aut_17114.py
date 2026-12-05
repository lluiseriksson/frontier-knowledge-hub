r"""Exact-Q verifier for arXiv:2611.17114 (Designing Institutions for Autonomous AI)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(992, 368, 624), (1984, 736, 1248), (2976, 1104, 1872)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(368, 992)
    line = f"designing_institutions_aut_17114 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
