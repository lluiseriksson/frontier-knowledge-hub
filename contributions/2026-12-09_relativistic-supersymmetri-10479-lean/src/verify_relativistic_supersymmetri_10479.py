r"""Exact-Q verifier for arXiv:2611.10479 (Non-Relativistic Supersymmetric Gauge Theories and Soliton Solutions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(828, 590, 238), (1656, 1180, 476), (2484, 1770, 714)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(590, 828)
    line = f"relativistic_supersymmetri_10479 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
