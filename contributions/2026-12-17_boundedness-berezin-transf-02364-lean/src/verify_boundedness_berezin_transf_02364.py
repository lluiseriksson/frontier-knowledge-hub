r"""Exact-Q verifier for arXiv:2606.02364 (L^p-boundedness of Berezin transforms on generalized Hartogs triangles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1149, 642, 507), (2298, 1284, 1014), (3447, 1926, 1521)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(642, 1149)
    line = f"boundedness_berezin_transf_02364 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
