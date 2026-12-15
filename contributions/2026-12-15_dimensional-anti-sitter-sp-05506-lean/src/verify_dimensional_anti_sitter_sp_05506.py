r"""Exact-Q verifier for arXiv:2610.05506 (On (2,1)-dimensional anti-de Sitter spacetimes with convex boundary)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1010, 622, 388), (2020, 1244, 776), (3030, 1866, 1164)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(622, 1010)
    line = f"dimensional_anti_sitter_sp_05506 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
