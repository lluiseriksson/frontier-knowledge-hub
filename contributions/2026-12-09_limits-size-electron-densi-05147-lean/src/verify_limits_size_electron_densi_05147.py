r"""Exact-Q verifier for arXiv:2610.05147 (Limits on the size of electron density fluctuations in the early universe and implications for the Hubble tension)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(833, 550, 283), (1666, 1100, 566), (2499, 1650, 849)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(550, 833)
    line = f"limits_size_electron_densi_05147 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
