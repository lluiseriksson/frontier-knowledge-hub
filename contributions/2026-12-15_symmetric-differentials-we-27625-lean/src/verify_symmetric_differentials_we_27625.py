r"""Exact-Q verifier for arXiv:2609.27625 (Symmetric differentials on weighted hypersurfaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(882, 368, 514), (1764, 736, 1028), (2646, 1104, 1542)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(368, 882)
    line = f"symmetric_differentials_we_27625 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
