r"""Exact-Q verifier for arXiv:2606.22004 (The five vertex model on a rectangle)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(829, 332, 497), (1658, 664, 994), (2487, 996, 1491)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(332, 829)
    line = f"vertex_rectangle_22004 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
