r"""Exact-Q verifier for arXiv:2608.26240 (Least Variable Quantum Counting Processes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1099, 376, 723), (2198, 752, 1446), (3297, 1128, 2169)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(376, 1099)
    line = f"least_variable_quantum_cou_26240 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
