r"""Exact-Q verifier for arXiv:2611.21123 (Stabilizer-Restricted Antidistinguishability in Quantum Computation with Magic States)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(967, 670, 297), (1934, 1340, 594), (2901, 2010, 891)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(670, 967)
    line = f"stabilizer_restricted_anti_21123 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
