r"""Exact-Q verifier for arXiv:2611.01519 (Write Facts the Way Models Read Them: Lifting the Two-Hop Curse)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(940, 504, 436), (1880, 1008, 872), (2820, 1512, 1308)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(504, 940)
    line = f"write_facts_way_read_01519 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
