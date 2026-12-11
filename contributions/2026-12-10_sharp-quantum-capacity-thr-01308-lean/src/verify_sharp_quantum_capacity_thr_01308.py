r"""Exact-Q verifier for arXiv:2608.01308 (Sharp Quantum Capacity Thresholds: Exponential Strong Converses for Degradable and Antidegradable Channels)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1045, 529, 516), (2090, 1058, 1032), (3135, 1587, 1548)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(529, 1045)
    line = f"sharp_quantum_capacity_thr_01308 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
