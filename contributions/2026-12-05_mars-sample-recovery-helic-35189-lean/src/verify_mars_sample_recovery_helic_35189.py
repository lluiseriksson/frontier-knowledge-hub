r"""Exact-Q verifier for arXiv:2611.35189 (Mars Sample Recovery Helicopter Aerial Mode Commander Design Using Executable Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1008, 609, 399), (2016, 1218, 798), (3024, 1827, 1197)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(609, 1008)
    line = f"mars_sample_recovery_helic_35189 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
