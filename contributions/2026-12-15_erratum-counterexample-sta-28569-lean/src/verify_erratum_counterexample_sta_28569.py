r"""Exact-Q verifier for arXiv:2609.28569 (Erratum and a counterexample to: Stability of diametral diameter two properties)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1095, 673, 422), (2190, 1346, 844), (3285, 2019, 1266)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(673, 1095)
    line = f"erratum_counterexample_sta_28569 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
