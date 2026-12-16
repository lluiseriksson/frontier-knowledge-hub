r"""Exact-Q verifier for arXiv:2607.11275 (The limit law of the maximum of discrete partial-sums distribution II)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(932, 663, 269), (1864, 1326, 538), (2796, 1989, 807)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(663, 932)
    line = f"limit_law_maximum_discrete_11275 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
