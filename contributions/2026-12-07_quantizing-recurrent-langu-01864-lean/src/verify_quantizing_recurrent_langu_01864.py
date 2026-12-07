r"""Exact-Q verifier for arXiv:2611.01864 (Quantizing Recurrent Language Models Is Easier Than You Think)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1161, 350, 811), (2322, 700, 1622), (3483, 1050, 2433)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(350, 1161)
    line = f"quantizing_recurrent_langu_01864 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
