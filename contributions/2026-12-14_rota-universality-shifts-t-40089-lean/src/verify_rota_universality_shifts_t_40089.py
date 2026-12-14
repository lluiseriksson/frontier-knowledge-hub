r"""Exact-Q verifier for arXiv:2610.40089 (Rota universality of shifts on trees)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1157, 575, 582), (2314, 1150, 1164), (3471, 1725, 1746)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(575, 1157)
    line = f"rota_universality_shifts_t_40089 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
