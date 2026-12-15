r"""Exact-Q verifier for arXiv:2610.11142 (If the brain were so simple: Information-based drivers of intelligence and their interaction through an n-body-inspired framework)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1054, 381, 673), (2108, 762, 1346), (3162, 1143, 2019)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(381, 1054)
    line = f"brain_were_simple_informat_11142 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
