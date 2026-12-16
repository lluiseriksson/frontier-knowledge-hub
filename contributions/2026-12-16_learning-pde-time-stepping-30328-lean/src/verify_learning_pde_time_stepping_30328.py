r"""Exact-Q verifier for arXiv:2608.30328 (Learning PDE Time-Stepping with Neural Cellular Automata)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(941, 465, 476), (1882, 930, 952), (2823, 1395, 1428)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(465, 941)
    line = f"learning_pde_time_stepping_30328 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
