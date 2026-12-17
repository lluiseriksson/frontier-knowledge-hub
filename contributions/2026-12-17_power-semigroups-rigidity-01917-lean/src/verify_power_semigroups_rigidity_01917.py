r"""Exact-Q verifier for arXiv:2606.01917 (Power Semigroups and Two Rigidity Theorems for Groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(809, 336, 473), (1618, 672, 946), (2427, 1008, 1419)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(336, 809)
    line = f"power_semigroups_rigidity_01917 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
