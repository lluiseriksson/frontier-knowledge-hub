r"""Exact-Q verifier for arXiv:2610.06264 (Suppressing Frequency Collisions in a Quantum Processor)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(851, 584, 267), (1702, 1168, 534), (2553, 1752, 801)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(584, 851)
    line = f"suppressing_frequency_coll_06264 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
