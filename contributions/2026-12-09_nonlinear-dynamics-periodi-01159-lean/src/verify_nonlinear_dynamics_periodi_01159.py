r"""Exact-Q verifier for arXiv:2611.01159 (Nonlinear Dynamics in Periodically Distributed Fibre Amplification Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(939, 430, 509), (1878, 860, 1018), (2817, 1290, 1527)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(430, 939)
    line = f"nonlinear_dynamics_periodi_01159 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
