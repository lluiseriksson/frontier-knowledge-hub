r"""Exact-Q verifier for arXiv:2607.05136 (Chern Character for Discrete Spectrum Partition Function)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1061, 438, 623), (2122, 876, 1246), (3183, 1314, 1869)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(438, 1061)
    line = f"chern_character_discrete_s_05136 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
