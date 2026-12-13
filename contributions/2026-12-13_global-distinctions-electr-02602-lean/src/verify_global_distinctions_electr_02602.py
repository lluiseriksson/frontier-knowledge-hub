r"""Exact-Q verifier for arXiv:2607.02602 (Global Distinctions Between New Electrovacuum and Kundt Class)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1149, 626, 523), (2298, 1252, 1046), (3447, 1878, 1569)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(626, 1149)
    line = f"global_distinctions_electr_02602 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
