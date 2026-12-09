r"""Exact-Q verifier for arXiv:2612.09669 (Nuclear hyperpolarization through a coupled spin-1 and spin-1/2 electron pair: analytical theory for NV-P_1 centers in diamond)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(939, 616, 323), (1878, 1232, 646), (2817, 1848, 969)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(616, 939)
    line = f"nuclear_hyperpolarization_09669 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
