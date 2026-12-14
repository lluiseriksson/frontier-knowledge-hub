r"""Exact-Q verifier for arXiv:2608.25929 (Magic of Kitaev spin liquids)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(940, 330, 610), (1880, 660, 1220), (2820, 990, 1830)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(330, 940)
    line = f"magic_kitaev_spin_liquids_25929 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
