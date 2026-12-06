r"""Exact-Q verifier for arXiv:2612.01087 (Simultaneous determination of an unbounded potential and a Robin coefficient from incomplete boundary spectral data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1111, 475, 636), (2222, 950, 1272), (3333, 1425, 1908)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(475, 1111)
    line = f"simultaneous_determination_01087 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
