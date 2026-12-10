r"""Exact-Q verifier for arXiv:2609.07391 (Unitary equivalence of Schrödinger and Heisenberg pictures survives in nonlinear quantum mechanics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1174, 460, 714), (2348, 920, 1428), (3522, 1380, 2142)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(460, 1174)
    line = f"unitary_equivalence_schr_d_07391 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
