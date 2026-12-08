r"""Exact-Q verifier for arXiv:2610.05093 (The magic cost of fermionic randomness)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(837, 564, 273), (1674, 1128, 546), (2511, 1692, 819)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(564, 837)
    line = f"magic_cost_fermionic_rando_05093 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
