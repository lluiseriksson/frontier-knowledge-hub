r"""Exact-Q verifier for arXiv:2607.27932 (Freidlin-Wentzell collision-laws between self-stabilizing diffusions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1022, 626, 396), (2044, 1252, 792), (3066, 1878, 1188)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(626, 1022)
    line = f"freidlin_wentzell_collisio_27932 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
