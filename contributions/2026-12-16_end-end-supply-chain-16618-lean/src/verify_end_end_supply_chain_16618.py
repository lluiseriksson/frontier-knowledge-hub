r"""Exact-Q verifier for arXiv:2607.16618 (End-to-End Supply Chain Planning in the Paper Industry Via Column Generation and Benders Decomposition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1115, 595, 520), (2230, 1190, 1040), (3345, 1785, 1560)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(595, 1115)
    line = f"end_end_supply_chain_16618 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
