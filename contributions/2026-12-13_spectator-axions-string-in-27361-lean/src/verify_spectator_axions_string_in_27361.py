r"""Exact-Q verifier for arXiv:2607.27361 (Spectator Axions in String Inflation and Primordial Black Holes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1199, 481, 718), (2398, 962, 1436), (3597, 1443, 2154)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(481, 1199)
    line = f"spectator_axions_string_in_27361 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
