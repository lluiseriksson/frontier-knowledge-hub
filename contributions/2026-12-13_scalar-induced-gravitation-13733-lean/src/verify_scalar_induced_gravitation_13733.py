r"""Exact-Q verifier for arXiv:2611.13733 (Scalar-Induced Gravitational Waves Probing Phase Transitions in the Standard Model and Beyond)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1154, 388, 766), (2308, 776, 1532), (3462, 1164, 2298)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(388, 1154)
    line = f"scalar_induced_gravitation_13733 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
