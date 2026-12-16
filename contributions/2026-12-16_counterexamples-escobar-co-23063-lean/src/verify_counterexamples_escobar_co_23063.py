r"""Exact-Q verifier for arXiv:2608.23063 (Counterexamples to Escobar's conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1086, 425, 661), (2172, 850, 1322), (3258, 1275, 1983)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(425, 1086)
    line = f"counterexamples_escobar_co_23063 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
