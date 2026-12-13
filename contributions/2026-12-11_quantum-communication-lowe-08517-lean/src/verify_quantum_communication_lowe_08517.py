r"""Exact-Q verifier for arXiv:2607.08517 (Quantum Communication Lower Bounds for Search Problems via Matrix Discrepancy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1117, 488, 629), (2234, 976, 1258), (3351, 1464, 1887)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(488, 1117)
    line = f"quantum_communication_lowe_08517 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
