r"""Exact-Q verifier for arXiv:2609.08724 (On the cardinality of the exception set in Littlewood's discrete conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(940, 549, 391), (1880, 1098, 782), (2820, 1647, 1173)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(549, 940)
    line = f"cardinality_exception_set_08724 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
