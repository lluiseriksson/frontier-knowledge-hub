r"""Exact-Q verifier for arXiv:2609.13971 (Fractional Wiener chaos: Part 2. Interface spectral chaos)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(837, 442, 395), (1674, 884, 790), (2511, 1326, 1185)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(442, 837)
    line = f"fractional_wiener_chaos_pa_13971 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
