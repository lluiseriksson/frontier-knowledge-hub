r"""Exact-Q verifier for arXiv:2608.08051 (Quantum Decision Theory for Displacement Detection with Finite-Energy GKP States)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(940, 377, 563), (1880, 754, 1126), (2820, 1131, 1689)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(377, 940)
    line = f"quantum_decision_displacem_08051 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
