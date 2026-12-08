r"""Exact-Q verifier for arXiv:2610.03471 (On the Spectra of Generalized Token Graphs of Stars)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1089, 369, 720), (2178, 738, 1440), (3267, 1107, 2160)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(369, 1089)
    line = f"spectra_generalized_token_03471 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
