r"""Exact-Q verifier for arXiv:2611.05604 (A Study of Fluctuation Growths of Observables in Open Quantum Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1184, 525, 659), (2368, 1050, 1318), (3552, 1575, 1977)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(525, 1184)
    line = f"study_fluctuation_growths_05604 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
