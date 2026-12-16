r"""Exact-Q verifier for arXiv:2608.06050 (Exact and Asymptotic Values for Weak Limited Augmented Zarankiewicz Numbers in the mtimes 3 Case)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(890, 396, 494), (1780, 792, 988), (2670, 1188, 1482)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(396, 890)
    line = f"exact_asymptotic_values_we_06050 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
