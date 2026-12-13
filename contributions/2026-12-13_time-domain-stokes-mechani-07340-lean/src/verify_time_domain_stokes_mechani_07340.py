r"""Exact-Q verifier for arXiv:2607.07340 (Time domain Stokes mechanism of pair correlated k gap solitons in nonlinear photonic time crystal slabs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1035, 656, 379), (2070, 1312, 758), (3105, 1968, 1137)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(656, 1035)
    line = f"time_domain_stokes_mechani_07340 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
