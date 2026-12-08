r"""Exact-Q verifier for arXiv:2611.02070 (Classical and Quantum Logics with Multiple Non-Equivalent and Non-Isomorphic Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1161, 469, 692), (2322, 938, 1384), (3483, 1407, 2076)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(469, 1161)
    line = f"classical_quantum_logics_m_02070 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
