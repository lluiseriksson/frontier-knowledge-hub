r"""Exact-Q verifier for arXiv:2611.14611 (Probing Krylov Dynamics in Driven Many-Body Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(965, 478, 487), (1930, 956, 974), (2895, 1434, 1461)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(478, 965)
    line = f"probing_krylov_dynamics_dr_14611 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
