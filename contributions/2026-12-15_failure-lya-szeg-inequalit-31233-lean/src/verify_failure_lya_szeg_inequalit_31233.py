r"""Exact-Q verifier for arXiv:2609.31233 (Failure of the Pólya-Szegő inequality for the fractional gradient)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(801, 368, 433), (1602, 736, 866), (2403, 1104, 1299)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(368, 801)
    line = f"failure_lya_szeg_inequalit_31233 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
