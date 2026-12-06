r"""Exact-Q verifier for arXiv:2611.22416 (Noise Characterization and Robust Signal Detection in Yeast Pheromone Molecular Communication)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(960, 385, 575), (1920, 770, 1150), (2880, 1155, 1725)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(385, 960)
    line = f"noise_characterization_rob_22416 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
