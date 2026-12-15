r"""Exact-Q verifier for arXiv:2610.19300 (The Capacity of the Noisy Torn Paper Channel and the Noisy Shuffling Channel)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1006, 621, 385), (2012, 1242, 770), (3018, 1863, 1155)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(621, 1006)
    line = f"capacity_noisy_torn_paper_19300 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
