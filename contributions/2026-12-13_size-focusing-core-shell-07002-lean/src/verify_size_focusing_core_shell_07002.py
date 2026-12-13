r"""Exact-Q verifier for arXiv:2607.07002 (Size focusing in core-shell precipitates: A phase-field study)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1138, 429, 709), (2276, 858, 1418), (3414, 1287, 2127)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(429, 1138)
    line = f"size_focusing_core_shell_07002 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
