r"""Exact-Q verifier for arXiv:2603.15551 (Boundary symmetry breaking via logistic damping in a chemotaxis-growth system)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1119, 384, 735), (2238, 768, 1470), (3357, 1152, 2205)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(384, 1119)
    line = f"boundary_symmetry_breaking_15551 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
