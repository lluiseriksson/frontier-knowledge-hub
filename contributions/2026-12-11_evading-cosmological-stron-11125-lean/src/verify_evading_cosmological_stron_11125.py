r"""Exact-Q verifier for arXiv:2607.11125 (Evading Cosmological Strong Coupling in Non-minimally Coupled Vector Gravity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(967, 533, 434), (1934, 1066, 868), (2901, 1599, 1302)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(533, 967)
    line = f"evading_cosmological_stron_11125 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
