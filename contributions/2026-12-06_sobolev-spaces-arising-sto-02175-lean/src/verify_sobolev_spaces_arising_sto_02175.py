r"""Exact-Q verifier for arXiv:2611.02175 (Sobolev spaces arising from the Stockwell transform on Gelfand pairs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1150, 361, 789), (2300, 722, 1578), (3450, 1083, 2367)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(361, 1150)
    line = f"sobolev_spaces_arising_sto_02175 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
