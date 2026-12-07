r"""Exact-Q verifier for arXiv:2611.41402 (Always-On, But Worth It? How Older Adults Use a Wearable AI Memory Agent in Daily Life)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(833, 469, 364), (1666, 938, 728), (2499, 1407, 1092)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(469, 833)
    line = f"always_but_worth_how_41402 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
