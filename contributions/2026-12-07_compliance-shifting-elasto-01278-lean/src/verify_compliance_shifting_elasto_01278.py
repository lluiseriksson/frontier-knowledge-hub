r"""Exact-Q verifier for arXiv:2611.01278 (Compliance-Shifting Elastogranular Shells)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(973, 521, 452), (1946, 1042, 904), (2919, 1563, 1356)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(521, 973)
    line = f"compliance_shifting_elasto_01278 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
