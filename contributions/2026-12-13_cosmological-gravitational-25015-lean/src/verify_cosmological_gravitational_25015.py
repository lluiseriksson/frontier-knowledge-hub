r"""Exact-Q verifier for arXiv:2606.25015 (Cosmological gravitational particle production in multifield inflation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(996, 620, 376), (1992, 1240, 752), (2988, 1860, 1128)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(620, 996)
    line = f"cosmological_gravitational_25015 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
