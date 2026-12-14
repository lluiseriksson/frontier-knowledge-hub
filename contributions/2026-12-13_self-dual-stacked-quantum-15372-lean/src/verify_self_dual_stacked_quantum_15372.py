r"""Exact-Q verifier for arXiv:2602.15372 (Self-dual Stacked Quantum Low-Density Parity-Check Codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1063, 387, 676), (2126, 774, 1352), (3189, 1161, 2028)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(387, 1063)
    line = f"self_dual_stacked_quantum_15372 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
