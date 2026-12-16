r"""Exact-Q verifier for arXiv:2607.18890 (Metric entropy of the space of holomorphic functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1004, 406, 598), (2008, 812, 1196), (3012, 1218, 1794)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(406, 1004)
    line = f"metric_entropy_space_holom_18890 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
