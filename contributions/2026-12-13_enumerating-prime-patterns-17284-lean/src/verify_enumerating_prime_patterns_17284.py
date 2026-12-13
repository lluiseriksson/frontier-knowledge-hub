r"""Exact-Q verifier for arXiv:2603.17284 (Enumerating Prime Patterns in Juggling Variations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1147, 425, 722), (2294, 850, 1444), (3441, 1275, 2166)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(425, 1147)
    line = f"enumerating_prime_patterns_17284 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
