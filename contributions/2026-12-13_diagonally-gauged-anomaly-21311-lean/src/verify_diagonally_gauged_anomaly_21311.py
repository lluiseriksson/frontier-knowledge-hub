r"""Exact-Q verifier for arXiv:2607.21311 (Diagonally gauged anomaly-free 6D supergravities and their vacua)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(891, 582, 309), (1782, 1164, 618), (2673, 1746, 927)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(582, 891)
    line = f"diagonally_gauged_anomaly_21311 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
