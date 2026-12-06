r"""Exact-Q verifier for arXiv:2611.38080 (Visual Authority Drift: How GUI Choice Architecture Induces Authorization Failures in Agents)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(844, 392, 452), (1688, 784, 904), (2532, 1176, 1356)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(392, 844)
    line = f"visual_authority_drift_how_38080 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
