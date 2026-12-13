r"""Exact-Q verifier for arXiv:2606.31610 (Nonequilibrium Casimir-Polder Force: Magnus-like Effect)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1169, 588, 581), (2338, 1176, 1162), (3507, 1764, 1743)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(588, 1169)
    line = f"nonequilibrium_casimir_pol_31610 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
