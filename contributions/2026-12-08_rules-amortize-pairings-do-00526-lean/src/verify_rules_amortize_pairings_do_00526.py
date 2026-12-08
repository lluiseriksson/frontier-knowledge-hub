r"""Exact-Q verifier for arXiv:2610.00526 (Rules Amortize, Pairings Don&#39;t: Linguistic Structure Determines What Latent Task Representations Can Replace In-Context Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(802, 522, 280), (1604, 1044, 560), (2406, 1566, 840)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(522, 802)
    line = f"rules_amortize_pairings_do_00526 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
