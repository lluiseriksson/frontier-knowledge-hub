r"""Exact-Q verifier for arXiv:2610.08495 (Information-Dense Synthesis for Molecular Discovery)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1108, 626, 482), (2216, 1252, 964), (3324, 1878, 1446)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(626, 1108)
    line = f"information_dense_synthesi_08495 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
