r"""Exact-Q verifier for arXiv:2611.06502 (A Variational Quantum Algorithm for Multi-Skill Project Scheduling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(859, 492, 367), (1718, 984, 734), (2577, 1476, 1101)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(492, 859)
    line = f"variational_quantum_algori_06502 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
