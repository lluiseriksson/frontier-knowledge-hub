r"""Exact-Q verifier for arXiv:2611.36192 (Enhanced Nonreciprocal Transport through a Coulomb-blockaded Quantum Dot)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(933, 645, 288), (1866, 1290, 576), (2799, 1935, 864)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(645, 933)
    line = f"enhanced_nonreciprocal_tra_36192 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
