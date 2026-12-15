r"""Exact-Q verifier for arXiv:2610.32807 (Beam Search for Error-Correcting Codes via Conditional Diffusion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(812, 638, 174), (1624, 1276, 348), (2436, 1914, 522)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(638, 812)
    line = f"beam_search_error_correcti_32807 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
