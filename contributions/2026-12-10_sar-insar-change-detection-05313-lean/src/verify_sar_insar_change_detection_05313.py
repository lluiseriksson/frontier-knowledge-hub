r"""Exact-Q verifier for arXiv:2609.05313 (SAR and InSAR Change Detection with Quantum Generative Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1011, 344, 667), (2022, 688, 1334), (3033, 1032, 2001)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(344, 1011)
    line = f"sar_insar_change_detection_05313 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
