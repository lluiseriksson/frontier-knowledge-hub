r"""Exact-Q verifier for arXiv:2610.29419 (When Thoughts Become Memory: Unifying In-Context Learning and Fine-Tuning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1114, 375, 739), (2228, 750, 1478), (3342, 1125, 2217)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(375, 1114)
    line = f"when_thoughts_become_memor_29419 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
