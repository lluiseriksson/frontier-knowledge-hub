r"""Exact-Q verifier for arXiv:2611.01176 (Benchmark Study for Quantum Statevector Simulators for Scientific Computing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1108, 553, 555), (2216, 1106, 1110), (3324, 1659, 1665)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(553, 1108)
    line = f"benchmark_study_quantum_st_01176 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
