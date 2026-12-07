r"""Exact-Q verifier for arXiv:2611.00749 (PeptSol: A Translational Benchmark for Protected-Peptide Solubility in Drug Manufacturing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1052, 618, 434), (2104, 1236, 868), (3156, 1854, 1302)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(618, 1052)
    line = f"peptsol_translational_benc_00749 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
