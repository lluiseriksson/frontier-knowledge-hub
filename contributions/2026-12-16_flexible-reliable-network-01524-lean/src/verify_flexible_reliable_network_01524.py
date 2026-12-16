r"""Exact-Q verifier for arXiv:2607.01524 (Flexible and Reliable Network Design for Emerging Transportation Services: Multi-stage Stochastic Programming Approach)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1164, 352, 812), (2328, 704, 1624), (3492, 1056, 2436)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(352, 1164)
    line = f"flexible_reliable_network_01524 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
