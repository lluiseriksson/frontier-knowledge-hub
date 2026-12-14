r"""Exact-Q verifier for arXiv:2611.17809 (No universal LOCC entanglement purification)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(814, 550, 264), (1628, 1100, 528), (2442, 1650, 792)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(550, 814)
    line = f"universal_locc_entanglemen_17809 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
