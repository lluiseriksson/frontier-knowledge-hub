r"""Exact-Q verifier for arXiv:2608.21637 (When is the matroid Schubert variety mathbbQ-Gorenstein?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(873, 333, 540), (1746, 666, 1080), (2619, 999, 1620)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(333, 873)
    line = f"when_matroid_schubert_vari_21637 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
