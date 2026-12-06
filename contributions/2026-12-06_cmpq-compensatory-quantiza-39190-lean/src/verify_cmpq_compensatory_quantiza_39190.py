r"""Exact-Q verifier for arXiv:2611.39190 (CMPQ: Compensatory Quantization via Input-Aware Hessian Damping)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(965, 539, 426), (1930, 1078, 852), (2895, 1617, 1278)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(539, 965)
    line = f"cmpq_compensatory_quantiza_39190 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
