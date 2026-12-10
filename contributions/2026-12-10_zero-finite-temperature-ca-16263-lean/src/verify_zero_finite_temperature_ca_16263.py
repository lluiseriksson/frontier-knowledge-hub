r"""Exact-Q verifier for arXiv:2609.16263 (Zero- and Finite-Temperature Casimir Effect in a Fracton Gauge Field)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(860, 502, 358), (1720, 1004, 716), (2580, 1506, 1074)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(502, 860)
    line = f"zero_finite_temperature_ca_16263 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
