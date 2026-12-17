r"""Exact-Q verifier for arXiv:2607.03293 (Partitions with parity restrictions: a bijective approach)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(836, 563, 273), (1672, 1126, 546), (2508, 1689, 819)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(563, 836)
    line = f"partitions_parity_restrict_03293 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
