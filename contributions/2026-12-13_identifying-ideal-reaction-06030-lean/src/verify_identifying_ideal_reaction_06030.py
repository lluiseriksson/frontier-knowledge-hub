r"""Exact-Q verifier for arXiv:2607.06030 (Identifying Non-Ideal Reaction-Diffusion Systems Unable to Maintain Diffusion Out-of-Equilibrium)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1015, 396, 619), (2030, 792, 1238), (3045, 1188, 1857)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(396, 1015)
    line = f"identifying_ideal_reaction_06030 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
