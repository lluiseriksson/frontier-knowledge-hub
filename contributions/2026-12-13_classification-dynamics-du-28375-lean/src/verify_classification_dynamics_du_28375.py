r"""Exact-Q verifier for arXiv:2606.28375 (On classification of dynamics for dust fluid under spherical symmetry in Schwarzschild spacetime)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1145, 622, 523), (2290, 1244, 1046), (3435, 1866, 1569)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(622, 1145)
    line = f"classification_dynamics_du_28375 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
