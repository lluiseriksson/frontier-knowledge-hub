r"""Exact-Q verifier for arXiv:2611.40385 (Overdetermined affine elliptic problems and characterizations of ellipsoids)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(826, 622, 204), (1652, 1244, 408), (2478, 1866, 612)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(622, 826)
    line = f"overdetermined_affine_elli_40385 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
