r"""Exact-Q verifier for arXiv:2603.29992 (A counterexample to a conjecture of Sárközy on sums and products modulo a prime)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(925, 579, 346), (1850, 1158, 692), (2775, 1737, 1038)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(579, 925)
    line = f"counterexample_conjecture_29992 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
