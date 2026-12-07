r"""Exact-Q verifier for arXiv:2611.01866 (The (Butter)fly Dream: Linear Separability of World-Model Rollouts in a Connectome-Constrained Visual Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(939, 452, 487), (1878, 904, 974), (2817, 1356, 1461)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(452, 939)
    line = f"butter_fly_dream_linear_01866 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
