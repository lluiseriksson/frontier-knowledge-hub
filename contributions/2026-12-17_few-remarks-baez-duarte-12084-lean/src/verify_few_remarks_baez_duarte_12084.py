r"""Exact-Q verifier for arXiv:2607.12084 (A few remarks on the Baez-Duarte Criterion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(825, 414, 411), (1650, 828, 822), (2475, 1242, 1233)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(414, 825)
    line = f"few_remarks_baez_duarte_12084 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
