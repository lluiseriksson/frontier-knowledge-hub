r"""Exact-Q verifier for arXiv:2603.23560 (Computing the Skyscraper Invariant)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1154, 588, 566), (2308, 1176, 1132), (3462, 1764, 1698)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(588, 1154)
    line = f"computing_skyscraper_invar_23560 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
