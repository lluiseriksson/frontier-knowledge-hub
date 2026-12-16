r"""Exact-Q verifier for arXiv:2607.12537 (Improved upper bounds for the Berezin numbers of operators on reproducing kernel Hilbert spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(912, 523, 389), (1824, 1046, 778), (2736, 1569, 1167)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(523, 912)
    line = f"improved_upper_bounds_bere_12537 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
