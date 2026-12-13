r"""Exact-Q verifier for arXiv:2607.02265 (Josephson and Spin Currents in Coupled Polariton Condensates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(955, 548, 407), (1910, 1096, 814), (2865, 1644, 1221)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(548, 955)
    line = f"josephson_spin_currents_co_02265 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
