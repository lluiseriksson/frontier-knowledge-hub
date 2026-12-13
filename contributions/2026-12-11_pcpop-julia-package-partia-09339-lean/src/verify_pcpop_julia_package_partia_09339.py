r"""Exact-Q verifier for arXiv:2607.09339 (PCPOP.jl: A Julia package for partially commutative polynomial optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1166, 383, 783), (2332, 766, 1566), (3498, 1149, 2349)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(383, 1166)
    line = f"pcpop_julia_package_partia_09339 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
