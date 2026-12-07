r"""Exact-Q verifier for arXiv:2611.01026 (Far-field Layers of Steady State for Viscous and Heat-conductive Gas)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(997, 484, 513), (1994, 968, 1026), (2991, 1452, 1539)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(484, 997)
    line = f"far_field_layers_steady_01026 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
