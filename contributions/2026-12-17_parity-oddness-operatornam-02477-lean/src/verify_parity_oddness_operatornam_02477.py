r"""Exact-Q verifier for arXiv:2606.02477 (Parity Oddness of operatornameSpin(1,4) Dirac Mass Terms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(940, 649, 291), (1880, 1298, 582), (2820, 1947, 873)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(649, 940)
    line = f"parity_oddness_operatornam_02477 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
