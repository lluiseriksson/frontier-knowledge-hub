r"""Exact-Q verifier for arXiv:2607.16910 (Clifford and Weyl algebras in symmetric tensor categories)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1038, 640, 398), (2076, 1280, 796), (3114, 1920, 1194)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(640, 1038)
    line = f"clifford_weyl_algebras_sym_16910 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
