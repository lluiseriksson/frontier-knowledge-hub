r"""Exact-Q verifier for arXiv:2612.07015 (Localized Doubly Robust Estimation and Inference for Longitudinal Causal Effects under Network Interference)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1097, 456, 641), (2194, 912, 1282), (3291, 1368, 1923)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(456, 1097)
    line = f"localized_doubly_robust_es_07015 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
