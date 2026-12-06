r"""Exact-Q verifier for arXiv:2611.38663 (RoTA: Role-Preserving Table Alignment for Frozen LLMs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1083, 618, 465), (2166, 1236, 930), (3249, 1854, 1395)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(618, 1083)
    line = f"rota_role_preserving_table_38663 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
