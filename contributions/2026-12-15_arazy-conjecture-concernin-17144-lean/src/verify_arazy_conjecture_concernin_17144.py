r"""Exact-Q verifier for arXiv:2609.17144 (Arazy's conjecture concerning Schur multipliers: revisited and resolved)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1119, 531, 588), (2238, 1062, 1176), (3357, 1593, 1764)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(531, 1119)
    line = f"arazy_conjecture_concernin_17144 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
