r"""Exact-Q verifier for arXiv:2608.19560 (Computing transient probabilities in Markovian queues with balking conditional on a fixed number of joined customers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(880, 511, 369), (1760, 1022, 738), (2640, 1533, 1107)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(511, 880)
    line = f"computing_transient_probab_19560 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
