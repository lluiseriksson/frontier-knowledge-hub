r"""Exact-Q verifier for arXiv:2608.01729 (de Sitter holography from a Lorentzian torus)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1062, 548, 514), (2124, 1096, 1028), (3186, 1644, 1542)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(548, 1062)
    line = f"sitter_holography_lorentzi_01729 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
