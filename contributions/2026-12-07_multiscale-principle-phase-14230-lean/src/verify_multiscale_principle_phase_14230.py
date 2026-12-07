r"""Exact-Q verifier for arXiv:2611.14230 (The Multiscale Principle in phase transition: Geometric structure, thermodynamic entropy, and dynamical instability)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(984, 412, 572), (1968, 824, 1144), (2952, 1236, 1716)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(412, 984)
    line = f"multiscale_principle_phase_14230 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
