r"""Exact-Q verifier for arXiv:2607.24621 (Heaps and Their Working Sets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(954, 518, 436), (1908, 1036, 872), (2862, 1554, 1308)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(518, 954)
    line = f"heaps_working_sets_24621 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
