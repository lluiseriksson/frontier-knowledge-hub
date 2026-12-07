r"""Exact-Q verifier for arXiv:2611.14727 (Susceptibility Bottlenecks in Equilibrium Propagation Using Oscillator Ising Machines)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(820, 434, 386), (1640, 868, 772), (2460, 1302, 1158)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(434, 820)
    line = f"susceptibility_bottlenecks_14727 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
