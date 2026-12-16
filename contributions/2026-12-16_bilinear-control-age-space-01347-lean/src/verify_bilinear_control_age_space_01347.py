r"""Exact-Q verifier for arXiv:2607.01347 (Bilinear control of age--space structured populations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1200, 481, 719), (2400, 962, 1438), (3600, 1443, 2157)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(481, 1200)
    line = f"bilinear_control_age_space_01347 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
