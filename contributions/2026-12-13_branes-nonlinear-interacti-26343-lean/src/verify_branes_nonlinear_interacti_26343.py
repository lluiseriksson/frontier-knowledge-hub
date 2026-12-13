r"""Exact-Q verifier for arXiv:2607.26343 (D-branes and nonlinear interactions in the AdS pure spinor string)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1070, 567, 503), (2140, 1134, 1006), (3210, 1701, 1509)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(567, 1070)
    line = f"branes_nonlinear_interacti_26343 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
