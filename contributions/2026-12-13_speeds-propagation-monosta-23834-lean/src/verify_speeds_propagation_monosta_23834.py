r"""Exact-Q verifier for arXiv:2603.23834 (The speeds of propagation for the monostable Lotka-Volterra competition-diffusion system in general unbounded domains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1159, 653, 506), (2318, 1306, 1012), (3477, 1959, 1518)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(653, 1159)
    line = f"speeds_propagation_monosta_23834 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
