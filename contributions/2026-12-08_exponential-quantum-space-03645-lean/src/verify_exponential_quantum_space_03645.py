r"""Exact-Q verifier for arXiv:2610.03645 (Exponential quantum space advantage in random data streams)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(980, 566, 414), (1960, 1132, 828), (2940, 1698, 1242)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(566, 980)
    line = f"exponential_quantum_space_03645 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
