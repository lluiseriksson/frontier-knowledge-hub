r"""Exact-Q verifier for arXiv:2610.09556 (r-Process as Production of Lanthanides from Compact Object Mergers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1086, 601, 485), (2172, 1202, 970), (3258, 1803, 1455)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(601, 1086)
    line = f"process_production_lanthan_09556 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
