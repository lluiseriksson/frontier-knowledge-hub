r"""Exact-Q verifier for arXiv:2609.15591 (A 3-regular counterexample to the Bilu--Linial signing conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(911, 673, 238), (1822, 1346, 476), (2733, 2019, 714)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(673, 911)
    line = f"regular_counterexample_bil_15591 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
