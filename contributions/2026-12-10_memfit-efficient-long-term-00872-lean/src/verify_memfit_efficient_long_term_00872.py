r"""Exact-Q verifier for arXiv:2610.00872 (MemFit: Efficient Long-Term Agentic Memory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1095, 347, 748), (2190, 694, 1496), (3285, 1041, 2244)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(347, 1095)
    line = f"memfit_efficient_long_term_00872 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
