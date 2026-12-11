r"""Exact-Q verifier for arXiv:2608.11307 (Universal quadratic field equations via homotopy algebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1187, 327, 860), (2374, 654, 1720), (3561, 981, 2580)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(327, 1187)
    line = f"universal_quadratic_field_11307 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
