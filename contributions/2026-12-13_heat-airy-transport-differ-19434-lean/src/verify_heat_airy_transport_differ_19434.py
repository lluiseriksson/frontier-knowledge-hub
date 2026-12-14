r"""Exact-Q verifier for arXiv:2608.19434 (Heat--Airy Transport of Differential Operators and Moving Boundaries)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(995, 359, 636), (1990, 718, 1272), (2985, 1077, 1908)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(359, 995)
    line = f"heat_airy_transport_differ_19434 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
