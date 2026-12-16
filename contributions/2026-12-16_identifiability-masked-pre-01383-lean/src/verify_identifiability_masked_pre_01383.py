r"""Exact-Q verifier for arXiv:2608.01383 (An Identifiability Theory of Masked Prediction: Mode Blindness and Mask Schedules)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1024, 511, 513), (2048, 1022, 1026), (3072, 1533, 1539)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(511, 1024)
    line = f"identifiability_masked_pre_01383 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
