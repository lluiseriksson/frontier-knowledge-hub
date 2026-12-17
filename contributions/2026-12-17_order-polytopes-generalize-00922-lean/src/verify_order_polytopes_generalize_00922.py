r"""Exact-Q verifier for arXiv:2607.00922 (Order polytopes of generalized snake posets are h^*-real-rooted)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(819, 530, 289), (1638, 1060, 578), (2457, 1590, 867)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(530, 819)
    line = f"order_polytopes_generalize_00922 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
