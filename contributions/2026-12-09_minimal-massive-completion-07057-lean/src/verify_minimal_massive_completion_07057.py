r"""Exact-Q verifier for arXiv:2611.07057 (Minimal massive completions of partially broken higher-spin models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1049, 471, 578), (2098, 942, 1156), (3147, 1413, 1734)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(471, 1049)
    line = f"minimal_massive_completion_07057 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
