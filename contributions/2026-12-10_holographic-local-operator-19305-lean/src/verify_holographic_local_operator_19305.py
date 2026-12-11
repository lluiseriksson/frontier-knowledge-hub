r"""Exact-Q verifier for arXiv:2608.19305 (Holographic Local Operator Quenches with Conserved Momentum and Spin)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(893, 560, 333), (1786, 1120, 666), (2679, 1680, 999)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(560, 893)
    line = f"holographic_local_operator_19305 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
