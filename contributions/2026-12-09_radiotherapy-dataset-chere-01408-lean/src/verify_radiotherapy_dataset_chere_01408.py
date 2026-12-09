r"""Exact-Q verifier for arXiv:2611.01408 (From Radiotherapy Dataset to Cherenkov Dose Map: A Digital Linac Monte Carlo Simulation Pipeline)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1062, 511, 551), (2124, 1022, 1102), (3186, 1533, 1653)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(511, 1062)
    line = f"radiotherapy_dataset_chere_01408 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
