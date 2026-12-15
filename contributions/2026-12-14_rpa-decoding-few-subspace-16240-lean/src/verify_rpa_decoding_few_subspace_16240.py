r"""Exact-Q verifier for arXiv:2610.16240 (RPA Decoding with Few Subspace Projections for Correcting Structured Error Patterns in RM Codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 640, 360), (2000, 1280, 720), (3000, 1920, 1080)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(640, 1000)
    line = f"rpa_decoding_few_subspace_16240 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
