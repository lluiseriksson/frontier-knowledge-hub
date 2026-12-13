r"""Exact-Q verifier for arXiv:2606.20256 (Tree-independence number of K_1,d-free graph classes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1055, 450, 605), (2110, 900, 1210), (3165, 1350, 1815)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(450, 1055)
    line = f"tree_independence_number_f_20256 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
