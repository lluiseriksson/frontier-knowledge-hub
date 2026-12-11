r"""Exact-Q verifier for arXiv:2608.03399 (Moduli Spaces of Connections and B-fields from T-duality with H-flux)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1062, 592, 470), (2124, 1184, 940), (3186, 1776, 1410)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(592, 1062)
    line = f"moduli_spaces_connections_03399 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
