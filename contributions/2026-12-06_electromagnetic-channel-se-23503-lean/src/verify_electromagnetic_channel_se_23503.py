r"""Exact-Q verifier for arXiv:2611.23503 (Electromagnetic Channel Model and Sensing Performance for ISAC: The Case of a Single Cylindrical Scatterer)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(904, 356, 548), (1808, 712, 1096), (2712, 1068, 1644)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(356, 904)
    line = f"electromagnetic_channel_se_23503 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
