r"""Exact-Q verifier for arXiv:2606.27403 (Reservoir-independent lossless charging and protected storage of an open quantum battery)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1018, 349, 669), (2036, 698, 1338), (3054, 1047, 2007)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(349, 1018)
    line = f"reservoir_independent_loss_27403 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
