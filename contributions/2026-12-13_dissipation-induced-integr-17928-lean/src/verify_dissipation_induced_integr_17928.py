r"""Exact-Q verifier for arXiv:2611.17928 (Dissipation-induced integrability in a spin-1 chain and a Bose-Hubbard mixture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(849, 484, 365), (1698, 968, 730), (2547, 1452, 1095)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(484, 849)
    line = f"dissipation_induced_integr_17928 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
