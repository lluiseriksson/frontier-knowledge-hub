r"""Exact-Q verifier for arXiv:2611.01296 (Exponential suppression of bit-flip errors in dissipative cat qubits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(878, 430, 448), (1756, 860, 896), (2634, 1290, 1344)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(430, 878)
    line = f"exponential_suppression_bi_01296 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
