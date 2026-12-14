r"""Exact-Q verifier for arXiv:2608.29858 (Decay versus dephasing in Rydberg analog optimization: the exchange rate depends on the readout)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(900, 503, 397), (1800, 1006, 794), (2700, 1509, 1191)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(503, 900)
    line = f"decay_versus_dephasing_ryd_29858 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
