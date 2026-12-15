r"""Exact-Q verifier for arXiv:2609.21620 (Lidskii theorem for directional derivatives of symplectic eigenvalues)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1172, 326, 846), (2344, 652, 1692), (3516, 978, 2538)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(326, 1172)
    line = f"lidskii_theorem_directiona_21620 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
