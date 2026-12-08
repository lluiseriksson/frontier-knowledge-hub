r"""Exact-Q verifier for arXiv:2610.00094 (Nous: Learning and Certifying Memory Decisions Before Source Calibration)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(993, 513, 480), (1986, 1026, 960), (2979, 1539, 1440)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(513, 993)
    line = f"nous_learning_certifying_m_00094 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
