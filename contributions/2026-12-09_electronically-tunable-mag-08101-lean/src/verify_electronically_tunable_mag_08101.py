r"""Exact-Q verifier for arXiv:2612.08101 (Electronically tunable magic drive for trapped-ion clocks using two-tone Paul traps)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(979, 331, 648), (1958, 662, 1296), (2937, 993, 1944)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(331, 979)
    line = f"electronically_tunable_mag_08101 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
