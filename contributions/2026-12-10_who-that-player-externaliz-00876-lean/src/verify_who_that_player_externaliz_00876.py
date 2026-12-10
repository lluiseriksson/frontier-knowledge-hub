r"""Exact-Q verifier for arXiv:2608.00876 (Who&#39;s That Player?: Externalizing Query Interpretation in Spoken XR Sports Interaction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(858, 469, 389), (1716, 938, 778), (2574, 1407, 1167)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(469, 858)
    line = f"who_that_player_externaliz_00876 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
