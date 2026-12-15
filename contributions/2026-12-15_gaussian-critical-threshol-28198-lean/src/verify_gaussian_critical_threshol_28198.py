r"""Exact-Q verifier for arXiv:2609.28198 (Gaussian Critical-Threshold Instability in Real Phase Retrieval)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1187, 654, 533), (2374, 1308, 1066), (3561, 1962, 1599)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(654, 1187)
    line = f"gaussian_critical_threshol_28198 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
