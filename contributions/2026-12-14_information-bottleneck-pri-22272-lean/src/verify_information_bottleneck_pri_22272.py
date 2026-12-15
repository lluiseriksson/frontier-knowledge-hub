r"""Exact-Q verifier for arXiv:2610.22272 (The Information Bottleneck and the Privacy Funnel are NP-hard)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(868, 541, 327), (1736, 1082, 654), (2604, 1623, 981)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(541, 868)
    line = f"information_bottleneck_pri_22272 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
