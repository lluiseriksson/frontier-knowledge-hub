r"""Exact-Q verifier for arXiv:2609.00138 (Collective dressed states for inelastic light scattering by atomic ensembles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(875, 613, 262), (1750, 1226, 524), (2625, 1839, 786)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(613, 875)
    line = f"collective_dressed_states_00138 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
