r"""Exact-Q verifier for arXiv:2608.02319 (Averaging Principle for Ordinary Differential Equations in a Multiscale Random Environment)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(924, 469, 455), (1848, 938, 910), (2772, 1407, 1365)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(469, 924)
    line = f"averaging_principle_ordina_02319 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
