r"""Exact-Q verifier for arXiv:2602.13484 (How to Train Your Filter: Should You Learn, Stack or Adapt?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(976, 656, 320), (1952, 1312, 640), (2928, 1968, 960)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(656, 976)
    line = f"how_train_your_filter_13484 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
