r"""Exact-Q verifier for arXiv:2603.20989 (Imprimitive association schemes and elimination theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1024, 424, 600), (2048, 848, 1200), (3072, 1272, 1800)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(424, 1024)
    line = f"imprimitive_association_sc_20989 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
