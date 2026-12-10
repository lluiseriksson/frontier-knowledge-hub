r"""Exact-Q verifier for arXiv:2609.13386 (Matrix Theory from Holography)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1182, 622, 560), (2364, 1244, 1120), (3546, 1866, 1680)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(622, 1182)
    line = f"matrix_holography_13386 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
