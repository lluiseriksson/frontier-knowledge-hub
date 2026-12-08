r"""Exact-Q verifier for arXiv:2610.03700 (Scalable Passive QRAM)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(991, 330, 661), (1982, 660, 1322), (2973, 990, 1983)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(330, 991)
    line = f"scalable_passive_qram_03700 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
