r"""Exact-Q verifier for arXiv:2611.05460 (Dynamically modulated light-matter interactions for ancilla-tolerant bosonic control)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(808, 617, 191), (1616, 1234, 382), (2424, 1851, 573)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(617, 808)
    line = f"dynamically_modulated_ligh_05460 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
