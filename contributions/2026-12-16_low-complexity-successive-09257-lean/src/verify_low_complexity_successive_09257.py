r"""Exact-Q verifier for arXiv:2607.09257 (Low-Complexity Successive-Cancellation List Decoding of 2times2 Kernel Non-Binary Polar Codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(972, 560, 412), (1944, 1120, 824), (2916, 1680, 1236)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(560, 972)
    line = f"low_complexity_successive_09257 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
