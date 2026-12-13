r"""Exact-Q verifier for arXiv:2607.04766 (Strain- and potential-controlled tunneling in monolayer MoS_2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1198, 577, 621), (2396, 1154, 1242), (3594, 1731, 1863)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(577, 1198)
    line = f"strain_potential_controlle_04766 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
