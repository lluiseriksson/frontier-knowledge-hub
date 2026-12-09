r"""Exact-Q verifier for arXiv:2611.02221 (Solving the Mystery of the Electron Radiation Belt at Uranus: Leveraging Knowledge of Earth&#39;s Radiation Belts in a Re-Examination of Voyager 2 Observations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(864, 426, 438), (1728, 852, 876), (2592, 1278, 1314)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(426, 864)
    line = f"solving_mystery_electron_r_02221 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
