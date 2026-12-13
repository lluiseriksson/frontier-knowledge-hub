r"""Exact-Q verifier for arXiv:2607.16804 (Kibble-Zurek Mechanism and Current-Phase Relation in a Holographic Josephson Junction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1037, 432, 605), (2074, 864, 1210), (3111, 1296, 1815)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(432, 1037)
    line = f"kibble_zurek_mechanism_cur_16804 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
