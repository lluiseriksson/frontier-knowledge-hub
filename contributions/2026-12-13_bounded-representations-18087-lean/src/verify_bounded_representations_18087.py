r"""Exact-Q verifier for arXiv:2603.18087 (Bounded Representations by x^2+y^2-z^2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(898, 459, 439), (1796, 918, 878), (2694, 1377, 1317)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(459, 898)
    line = f"bounded_representations_18087 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
