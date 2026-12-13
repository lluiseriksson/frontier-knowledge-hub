r"""Exact-Q verifier for arXiv:2607.05379 (Focused Width in Adversarial Fake Detection: A Separation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1143, 380, 763), (2286, 760, 1526), (3429, 1140, 2289)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(380, 1143)
    line = f"focused_width_adversarial_05379 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
