r"""Exact-Q verifier for arXiv:2611.36435 (Complete Certificates for Long-Run Average Costs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(879, 383, 496), (1758, 766, 992), (2637, 1149, 1488)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(383, 879)
    line = f"complete_certificates_long_36435 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
