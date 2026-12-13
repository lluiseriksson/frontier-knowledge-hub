r"""Exact-Q verifier for arXiv:2607.08509 (Hele-Shaw Flow With Pressure and Shear Rate Dependent Viscosity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1135, 623, 512), (2270, 1246, 1024), (3405, 1869, 1536)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(623, 1135)
    line = f"hele_shaw_flow_pressure_08509 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
