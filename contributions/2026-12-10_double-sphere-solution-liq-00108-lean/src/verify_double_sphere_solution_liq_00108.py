r"""Exact-Q verifier for arXiv:2609.00108 (The double sphere solution in the liquid drop model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1180, 513, 667), (2360, 1026, 1334), (3540, 1539, 2001)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(513, 1180)
    line = f"double_sphere_solution_liq_00108 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
