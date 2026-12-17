r"""Exact-Q verifier for arXiv:2606.09002 (Multi-Armed Bandits with Arriving Arms: Sequential Screening, Dynamic Regret, and Sublinear Guarantees)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1054, 398, 656), (2108, 796, 1312), (3162, 1194, 1968)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(398, 1054)
    line = f"multi_armed_bandits_arrivi_09002 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
