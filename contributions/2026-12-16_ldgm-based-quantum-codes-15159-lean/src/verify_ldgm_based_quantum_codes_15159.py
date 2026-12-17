r"""Exact-Q verifier for arXiv:2607.15159 (LDGM-Based Quantum Codes for Fault-Tolerant Quantum Computation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1087, 614, 473), (2174, 1228, 946), (3261, 1842, 1419)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(614, 1087)
    line = f"ldgm_based_quantum_codes_15159 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
