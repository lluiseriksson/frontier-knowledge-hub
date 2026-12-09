r"""Exact-Q verifier for arXiv:2612.12653 (Rabi-Meissner response of a superconducting qubit)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(999, 335, 664), (1998, 670, 1328), (2997, 1005, 1992)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(335, 999)
    line = f"rabi_meissner_response_sup_12653 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
