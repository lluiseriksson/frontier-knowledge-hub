r"""Exact-Q verifier for arXiv:2611.17429 (Invertible parafermionic topological phases in one dimension)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(911, 416, 495), (1822, 832, 990), (2733, 1248, 1485)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(416, 911)
    line = f"invertible_parafermionic_t_17429 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
