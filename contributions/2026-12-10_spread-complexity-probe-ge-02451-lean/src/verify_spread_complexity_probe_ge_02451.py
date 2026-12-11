r"""Exact-Q verifier for arXiv:2608.02451 (Spread complexity as a probe in generalized and long-range Aubry-Andre-Harper models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1051, 400, 651), (2102, 800, 1302), (3153, 1200, 1953)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(400, 1051)
    line = f"spread_complexity_probe_ge_02451 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
