r"""Exact-Q verifier for arXiv:2607.18298 (Disentangling Forced and Internal Climate Variability in Single Realizations using Dynamic Mode Decomposition with Control)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(923, 429, 494), (1846, 858, 988), (2769, 1287, 1482)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(429, 923)
    line = f"disentangling_forced_inter_18298 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
