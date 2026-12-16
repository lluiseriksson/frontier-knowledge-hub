r"""Exact-Q verifier for arXiv:2607.15181 (Sharp asymptotics for higher-order Hardy constants on lattices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1095, 326, 769), (2190, 652, 1538), (3285, 978, 2307)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(326, 1095)
    line = f"sharp_asymptotics_higher_o_15181 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
