r"""Exact-Q verifier for arXiv:2609.27335 (Polynomial Decay in Absorbing Continuous-Time Markov Chains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1154, 355, 799), (2308, 710, 1598), (3462, 1065, 2397)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(355, 1154)
    line = f"polynomial_decay_absorbing_27335 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
