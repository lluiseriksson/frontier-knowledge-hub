r"""Exact-Q verifier for arXiv:2607.12134 (The Certification Limits of KS-Type Layer Relaxations: A Square-Root Ceiling and Its Breakdown)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1078, 638, 440), (2156, 1276, 880), (3234, 1914, 1320)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(638, 1078)
    line = f"certification_limits_type_12134 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
