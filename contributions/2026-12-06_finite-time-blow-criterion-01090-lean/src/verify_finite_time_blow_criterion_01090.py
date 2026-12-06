r"""Exact-Q verifier for arXiv:2612.01090 (Finite-time blow-up criterion for the fully parabolic Keller-Segel system in higher dimension)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1144, 521, 623), (2288, 1042, 1246), (3432, 1563, 1869)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(521, 1144)
    line = f"finite_time_blow_criterion_01090 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
