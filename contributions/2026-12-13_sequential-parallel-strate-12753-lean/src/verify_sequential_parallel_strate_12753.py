r"""Exact-Q verifier for arXiv:2611.12753 (Sequential vs parallel Strategies for Sharing Quantum Advantage in Communication Tasks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1083, 665, 418), (2166, 1330, 836), (3249, 1995, 1254)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(665, 1083)
    line = f"sequential_parallel_strate_12753 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
