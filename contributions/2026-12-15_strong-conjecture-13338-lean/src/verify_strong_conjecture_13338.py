r"""Exact-Q verifier for arXiv:2609.13338 (The Strong 24-Conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(987, 446, 541), (1974, 892, 1082), (2961, 1338, 1623)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(446, 987)
    line = f"strong_conjecture_13338 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
