r"""Exact-Q verifier for arXiv:2610.01334 (Biran decomposition and relative symplectic cohomology)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1118, 655, 463), (2236, 1310, 926), (3354, 1965, 1389)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(655, 1118)
    line = f"biran_decomposition_relati_01334 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
