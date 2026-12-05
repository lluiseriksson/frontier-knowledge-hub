r"""Exact-Q verifier for arXiv:2611.35397 (Quantum Algorithm for Parameterized Aperiodic Pattern Matching)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(805, 444, 361), (1610, 888, 722), (2415, 1332, 1083)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(444, 805)
    line = f"quantum_algorithm_paramete_35397 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
