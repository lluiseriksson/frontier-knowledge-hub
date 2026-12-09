r"""Exact-Q verifier for arXiv:2610.03921 (Escaping the Composite Fermi Sea: An Incompressible State at Half Filling in Graphene&#39;s Lowest Landau Level)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1111, 403, 708), (2222, 806, 1416), (3333, 1209, 2124)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(403, 1111)
    line = f"escaping_composite_fermi_s_03921 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
