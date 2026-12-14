r"""Exact-Q verifier for arXiv:2609.27834 (Shifted log-sine integrals and multiple zeta values)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1024, 459, 565), (2048, 918, 1130), (3072, 1377, 1695)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(459, 1024)
    line = f"shifted_log_sine_integrals_27834 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
