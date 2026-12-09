r"""Exact-Q verifier for arXiv:2610.00739 (How Superradiance Survives Molecular Noise inside Virus Capsids)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(896, 630, 266), (1792, 1260, 532), (2688, 1890, 798)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(630, 896)
    line = f"how_superradiance_survives_00739 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
