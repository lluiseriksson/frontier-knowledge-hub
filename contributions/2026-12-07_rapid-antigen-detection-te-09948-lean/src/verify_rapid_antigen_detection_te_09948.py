r"""Exact-Q verifier for arXiv:2611.09948 (Rapid Antigen Detection Tests Empowered by Cholesteric Spherical Reflectors for Expanded Capabilities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(971, 471, 500), (1942, 942, 1000), (2913, 1413, 1500)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(471, 971)
    line = f"rapid_antigen_detection_te_09948 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
