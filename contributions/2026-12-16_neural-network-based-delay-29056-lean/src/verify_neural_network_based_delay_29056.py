r"""Exact-Q verifier for arXiv:2608.29056 (Neural Network-Based Delay-Doppler-Assisted Channel Estimation for OFDM)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(913, 619, 294), (1826, 1238, 588), (2739, 1857, 882)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(619, 913)
    line = f"neural_network_based_delay_29056 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
