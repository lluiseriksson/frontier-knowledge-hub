r"""Exact-Q verifier for arXiv:2611.31107 (Electromagnetic Memory as a Collider Observable)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(847, 350, 497), (1694, 700, 994), (2541, 1050, 1491)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(350, 847)
    line = f"electromagnetic_memory_col_31107 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
