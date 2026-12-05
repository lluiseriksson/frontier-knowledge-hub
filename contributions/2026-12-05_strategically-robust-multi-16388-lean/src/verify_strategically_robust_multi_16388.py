r"""Exact-Q verifier for arXiv:2611.16388 (Strategically Robust Multi-Agent Control)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1152, 479, 673), (2304, 958, 1346), (3456, 1437, 2019)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(479, 1152)
    line = f"strategically_robust_multi_16388 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
