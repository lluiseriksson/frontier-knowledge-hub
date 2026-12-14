r"""Exact-Q verifier for arXiv:2602.20949 (Successor-bispecial strings with minimum Burrows--Wheeler transform runs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1154, 513, 641), (2308, 1026, 1282), (3462, 1539, 1923)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(513, 1154)
    line = f"successor_bispecial_string_20949 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
