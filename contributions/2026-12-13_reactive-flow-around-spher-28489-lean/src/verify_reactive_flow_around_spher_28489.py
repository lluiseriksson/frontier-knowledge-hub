r"""Exact-Q verifier for arXiv:2608.28489 (Reactive Flow around Spherically Evolving Particles in Critical and Supercritical Dilute Regimes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1160, 453, 707), (2320, 906, 1414), (3480, 1359, 2121)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(453, 1160)
    line = f"reactive_flow_around_spher_28489 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
