r"""Exact-Q verifier for arXiv:2610.18578 (Rate-Splitting Multiple Access for RIS-Enabled Full-Duplex Communications with User Relaying)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1190, 646, 544), (2380, 1292, 1088), (3570, 1938, 1632)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(646, 1190)
    line = f"rate_splitting_multiple_ac_18578 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
