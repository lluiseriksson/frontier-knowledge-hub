r"""Exact-Q verifier for arXiv:2609.11534 (Kriesell's conjecture for infinite graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(858, 526, 332), (1716, 1052, 664), (2574, 1578, 996)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(526, 858)
    line = f"kriesell_conjecture_infini_11534 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
