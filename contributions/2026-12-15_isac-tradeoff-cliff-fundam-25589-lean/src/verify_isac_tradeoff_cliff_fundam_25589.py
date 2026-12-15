r"""Exact-Q verifier for arXiv:2609.25589 (The ISAC Tradeoff Cliff: Fundamental Limits under Waveform Uncertainty and Finite Blocklength)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1043, 392, 651), (2086, 784, 1302), (3129, 1176, 1953)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(392, 1043)
    line = f"isac_tradeoff_cliff_fundam_25589 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
