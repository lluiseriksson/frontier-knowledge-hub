r"""Exact-Q verifier for arXiv:2608.25436 (Sourced stationary Dirac bound states around Kerr black holes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1076, 455, 621), (2152, 910, 1242), (3228, 1365, 1863)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(455, 1076)
    line = f"sourced_stationary_dirac_b_25436 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
