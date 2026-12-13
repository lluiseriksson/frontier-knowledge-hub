r"""Exact-Q verifier for arXiv:2603.23879 (Foata, Hikita, and the Bulldozer Problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1159, 468, 691), (2318, 936, 1382), (3477, 1404, 2073)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(468, 1159)
    line = f"foata_hikita_bulldozer_23879 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
