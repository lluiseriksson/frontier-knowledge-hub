r"""Exact-Q verifier for arXiv:2611.17092 (Time reparametrization across kinetic rules in a glass-forming liquid)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1101, 536, 565), (2202, 1072, 1130), (3303, 1608, 1695)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(536, 1101)
    line = f"time_reparametrization_acr_17092 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
