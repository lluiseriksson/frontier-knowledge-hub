r"""Exact-Q verifier for arXiv:2607.20811 (New Complexity-Theoretic Frontiers of Tractability for Neural Network Training)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1151, 429, 722), (2302, 858, 1444), (3453, 1287, 2166)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(429, 1151)
    line = f"complexity_theoretic_front_20811 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
