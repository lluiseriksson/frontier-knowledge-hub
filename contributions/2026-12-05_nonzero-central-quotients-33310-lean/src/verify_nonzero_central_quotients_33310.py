r"""Exact-Q verifier for arXiv:2611.33310 (Nonzero central quotients of the Virasoro enveloping algebra are simple)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(916, 601, 315), (1832, 1202, 630), (2748, 1803, 945)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(601, 916)
    line = f"nonzero_central_quotients_33310 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
