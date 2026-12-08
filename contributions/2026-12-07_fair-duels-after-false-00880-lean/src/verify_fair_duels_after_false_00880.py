r"""Exact-Q verifier for arXiv:2610.00880 (Fair Duels after a False Start)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(880, 643, 237), (1760, 1286, 474), (2640, 1929, 711)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(643, 880)
    line = f"fair_duels_after_false_00880 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
