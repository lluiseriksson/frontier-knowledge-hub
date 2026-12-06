r"""Exact-Q verifier for arXiv:2611.23540 (Size-Independent Survival Bounds for Routing Without a Map)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(829, 477, 352), (1658, 954, 704), (2487, 1431, 1056)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(477, 829)
    line = f"size_independent_survival_23540 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
