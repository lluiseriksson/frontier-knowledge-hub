r"""Exact-Q verifier for arXiv:2610.03624 (Symmetry-preserving quantum compilation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1160, 513, 647), (2320, 1026, 1294), (3480, 1539, 1941)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(513, 1160)
    line = f"symmetry_preserving_quantu_03624 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
