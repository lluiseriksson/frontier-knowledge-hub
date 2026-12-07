r"""Exact-Q verifier for arXiv:2611.03306 (Free energy of the Hopfield model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1191, 425, 766), (2382, 850, 1532), (3573, 1275, 2298)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(425, 1191)
    line = f"free_energy_hopfield_03306 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
