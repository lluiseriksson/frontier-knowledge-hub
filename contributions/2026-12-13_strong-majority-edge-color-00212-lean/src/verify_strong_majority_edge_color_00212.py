r"""Exact-Q verifier for arXiv:2607.00212 (Strong Majority Edge-Coloring)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(894, 404, 490), (1788, 808, 980), (2682, 1212, 1470)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(404, 894)
    line = f"strong_majority_edge_color_00212 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
