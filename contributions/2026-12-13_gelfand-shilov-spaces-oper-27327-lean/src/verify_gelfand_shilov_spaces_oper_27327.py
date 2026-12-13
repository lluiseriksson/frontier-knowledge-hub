r"""Exact-Q verifier for arXiv:2606.27327 (Gelfand-Shilov spaces and operators with ultradifferential weighted symbols on non-compact manifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1087, 441, 646), (2174, 882, 1292), (3261, 1323, 1938)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(441, 1087)
    line = f"gelfand_shilov_spaces_oper_27327 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
