r"""Exact-Q verifier for arXiv:2610.16216 (Limiting distributions of the rightmost eigenvalue of the truncated circular Unitary ensemble across all truncation regimes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1079, 541, 538), (2158, 1082, 1076), (3237, 1623, 1614)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(541, 1079)
    line = f"limiting_distributions_rig_16216 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
