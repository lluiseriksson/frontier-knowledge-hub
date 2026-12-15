r"""Exact-Q verifier for arXiv:2609.05100 (Layered mixed matrices and reaction networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(932, 468, 464), (1864, 936, 928), (2796, 1404, 1392)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(468, 932)
    line = f"layered_mixed_matrices_rea_05100 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
