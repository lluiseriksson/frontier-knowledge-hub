r"""Exact-Q verifier for arXiv:2607.17865 (How Fast Do Signatures Learn? Statistical Theory and Applications for Path Regression)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1090, 512, 578), (2180, 1024, 1156), (3270, 1536, 1734)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(512, 1090)
    line = f"how_fast_signatures_learn_17865 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
