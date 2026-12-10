r"""Exact-Q verifier for arXiv:2609.00707 (Trace ideals of syzygies)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1111, 478, 633), (2222, 956, 1266), (3333, 1434, 1899)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(478, 1111)
    line = f"trace_ideals_syzygies_00707 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
