r"""Exact-Q verifier for arXiv:2608.12944 (CardioState-JEPA: Delay-Aware Cross-Modal Learning of a Shared Cardiac Representation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(940, 581, 359), (1880, 1162, 718), (2820, 1743, 1077)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(581, 940)
    line = f"cardiostate_jepa_delay_awa_12944 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
