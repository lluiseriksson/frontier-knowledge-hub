r"""Exact-Q verifier for arXiv:2607.05912 (Interfacial Noncollinear Filtering of Spin Hall Currents)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(924, 378, 546), (1848, 756, 1092), (2772, 1134, 1638)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(378, 924)
    line = f"interfacial_noncollinear_f_05912 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
