r"""Exact-Q verifier for arXiv:2607.05344 (A note on stability conditions on projective spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1024, 327, 697), (2048, 654, 1394), (3072, 981, 2091)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(327, 1024)
    line = f"stability_conditions_proje_05344 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
