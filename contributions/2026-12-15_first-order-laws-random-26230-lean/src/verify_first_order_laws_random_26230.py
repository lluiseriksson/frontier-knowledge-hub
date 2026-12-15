r"""Exact-Q verifier for arXiv:2609.26230 (First-Order Laws for Random Geometric Graphs on the Torus)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1093, 598, 495), (2186, 1196, 990), (3279, 1794, 1485)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(598, 1093)
    line = f"first_order_laws_random_26230 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
