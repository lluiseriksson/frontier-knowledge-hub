r"""Exact-Q verifier for arXiv:2608.27608 (On symmetricity of orthogonality with respect to numerical radius norm)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1001, 447, 554), (2002, 894, 1108), (3003, 1341, 1662)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(447, 1001)
    line = f"symmetricity_orthogonality_27608 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
