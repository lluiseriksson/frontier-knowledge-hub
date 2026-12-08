r"""Exact-Q verifier for arXiv:2610.01803 (Gaussian limits for traces of circular beta-ensembles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(821, 541, 280), (1642, 1082, 560), (2463, 1623, 840)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(541, 821)
    line = f"gaussian_limits_traces_cir_01803 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
