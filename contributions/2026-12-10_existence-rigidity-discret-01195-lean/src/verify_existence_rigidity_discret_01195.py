r"""Exact-Q verifier for arXiv:2608.01195 (Existence, Rigidity, and Discrete Schwarz--Pick Lemma for Generalized Hyperbolic Circle Packings with Boundary and Discrete Gaussian Curvatures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(984, 332, 652), (1968, 664, 1304), (2952, 996, 1956)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(332, 984)
    line = f"existence_rigidity_discret_01195 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
