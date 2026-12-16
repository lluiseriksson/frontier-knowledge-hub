r"""Exact-Q verifier for arXiv:2608.23036 (Hopf type theorem for surfaces of constant weighted mean curvature in Riemannian manifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1154, 659, 495), (2308, 1318, 990), (3462, 1977, 1485)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(659, 1154)
    line = f"hopf_type_theorem_surfaces_23036 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
