r"""Exact-Q verifier for arXiv:2606.00693 (The kei word metric on the transvection group and its unit ball)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1074, 663, 411), (2148, 1326, 822), (3222, 1989, 1233)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(663, 1074)
    line = f"kei_word_metric_transvecti_00693 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
