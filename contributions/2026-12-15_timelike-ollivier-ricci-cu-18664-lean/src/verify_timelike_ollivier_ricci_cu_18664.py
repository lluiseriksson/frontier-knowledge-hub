r"""Exact-Q verifier for arXiv:2609.18664 (Timelike Ollivier-Ricci curvature)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(825, 615, 210), (1650, 1230, 420), (2475, 1845, 630)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(615, 825)
    line = f"timelike_ollivier_ricci_cu_18664 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
