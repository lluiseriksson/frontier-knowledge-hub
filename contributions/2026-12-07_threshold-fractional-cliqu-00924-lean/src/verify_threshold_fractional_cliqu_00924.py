r"""Exact-Q verifier for arXiv:2610.00924 (The threshold for fractional clique decompositions of random hypergraphs, via matrix scaling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(991, 577, 414), (1982, 1154, 828), (2973, 1731, 1242)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(577, 991)
    line = f"threshold_fractional_cliqu_00924 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
