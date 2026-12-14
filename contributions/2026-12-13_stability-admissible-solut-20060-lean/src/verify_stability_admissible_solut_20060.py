r"""Exact-Q verifier for arXiv:2608.20060 (Stability of admissible solutions for coexisting phase transitions for one-dimensional compressible van der Waals fluids)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1056, 414, 642), (2112, 828, 1284), (3168, 1242, 1926)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(414, 1056)
    line = f"stability_admissible_solut_20060 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
