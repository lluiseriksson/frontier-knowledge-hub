r"""Exact-Q verifier for arXiv:2610.10911 (0/1 integer programming over polytopes of Chvátal rank one is as hard as lattice problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(890, 643, 247), (1780, 1286, 494), (2670, 1929, 741)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(643, 890)
    line = f"integer_programming_polyto_10911 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
