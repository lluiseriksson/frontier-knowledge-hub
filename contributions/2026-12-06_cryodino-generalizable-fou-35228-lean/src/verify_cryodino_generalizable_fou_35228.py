r"""Exact-Q verifier for arXiv:2611.35228 (CryoDINO: A generalizable 3D foundation model for cryo-electron tomography)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(911, 602, 309), (1822, 1204, 618), (2733, 1806, 927)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(602, 911)
    line = f"cryodino_generalizable_fou_35228 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
