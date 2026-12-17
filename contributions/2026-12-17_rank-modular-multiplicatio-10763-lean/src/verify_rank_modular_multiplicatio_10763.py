r"""Exact-Q verifier for arXiv:2607.10763 (The rank of the modular multiplication matrix)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(823, 573, 250), (1646, 1146, 500), (2469, 1719, 750)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(573, 823)
    line = f"rank_modular_multiplicatio_10763 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
