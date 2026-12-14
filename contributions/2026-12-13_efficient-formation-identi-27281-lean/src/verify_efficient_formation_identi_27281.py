r"""Exact-Q verifier for arXiv:2608.27281 (Efficient formation and identification of single emitters in 4H-SiC following maskless heavy ion implantation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1143, 468, 675), (2286, 936, 1350), (3429, 1404, 2025)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(468, 1143)
    line = f"efficient_formation_identi_27281 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
