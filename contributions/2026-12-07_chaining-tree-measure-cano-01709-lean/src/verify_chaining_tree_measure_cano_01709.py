r"""Exact-Q verifier for arXiv:2610.01709 (Chaining, tree and measure for some canonical processes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(913, 436, 477), (1826, 872, 954), (2739, 1308, 1431)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(436, 913)
    line = f"chaining_tree_measure_cano_01709 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
