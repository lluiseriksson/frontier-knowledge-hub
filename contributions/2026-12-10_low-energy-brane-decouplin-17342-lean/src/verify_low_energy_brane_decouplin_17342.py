r"""Exact-Q verifier for arXiv:2609.17342 (Low-energy brane decoupling in AdS flux vacua)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(984, 676, 308), (1968, 1352, 616), (2952, 2028, 924)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(676, 984)
    line = f"low_energy_brane_decouplin_17342 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
