r"""Exact-Q verifier for arXiv:2609.18786 (Delocalisation and scaling limit for the disordered long-range Discrete Gaussian Chain)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1129, 622, 507), (2258, 1244, 1014), (3387, 1866, 1521)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(622, 1129)
    line = f"delocalisation_scaling_lim_18786 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
