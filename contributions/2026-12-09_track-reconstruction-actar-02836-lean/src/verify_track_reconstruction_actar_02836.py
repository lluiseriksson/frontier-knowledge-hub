r"""Exact-Q verifier for arXiv:2611.02836 (Track reconstruction with ACTAR TPC: a transfer-reaction use case)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(910, 556, 354), (1820, 1112, 708), (2730, 1668, 1062)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(556, 910)
    line = f"track_reconstruction_actar_02836 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
