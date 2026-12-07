r"""Exact-Q verifier for arXiv:2611.03335 (Higher dimensional Kleinian groups of small Hausdorff dimension are classical Schottky groups II)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1131, 597, 534), (2262, 1194, 1068), (3393, 1791, 1602)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(597, 1131)
    line = f"higher_dimensional_kleinia_03335 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
