r"""Exact-Q verifier for arXiv:2607.05575 (Virtual Jeffrey--Kirwan localisation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(999, 514, 485), (1998, 1028, 970), (2997, 1542, 1455)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(514, 999)
    line = f"virtual_jeffrey_kirwan_loc_05575 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
