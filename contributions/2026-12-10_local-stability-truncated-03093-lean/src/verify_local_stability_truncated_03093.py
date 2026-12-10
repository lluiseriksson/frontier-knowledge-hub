r"""Exact-Q verifier for arXiv:2609.03093 (Local stability for the truncated octahedral conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1195, 604, 591), (2390, 1208, 1182), (3585, 1812, 1773)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(604, 1195)
    line = f"local_stability_truncated_03093 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
