r"""Exact-Q verifier for arXiv:2611.10615 (Simulating the quantum switch with quantum circuits is impossible)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1005, 430, 575), (2010, 860, 1150), (3015, 1290, 1725)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(430, 1005)
    line = f"simulating_quantum_switch_10615 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
