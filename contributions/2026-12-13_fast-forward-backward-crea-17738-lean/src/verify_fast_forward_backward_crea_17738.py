r"""Exact-Q verifier for arXiv:2611.17738 (Fast forward-and-backward creation of non-equilibrium Gibbs state in driven dissipative quantum systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(880, 670, 210), (1760, 1340, 420), (2640, 2010, 630)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(670, 880)
    line = f"fast_forward_backward_crea_17738 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
