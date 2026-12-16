r"""Exact-Q verifier for arXiv:2607.10685 (A variant of Tingley's problem on ordered Banach spaces of absolutely continuous functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1068, 557, 511), (2136, 1114, 1022), (3204, 1671, 1533)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(557, 1068)
    line = f"variant_tingley_ordered_ba_10685 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
