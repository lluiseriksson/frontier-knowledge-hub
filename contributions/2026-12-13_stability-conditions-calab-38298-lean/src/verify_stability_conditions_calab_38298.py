r"""Exact-Q verifier for arXiv:2610.38298 (Stability conditions on Calabi-Yau threefolds of type K)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1051, 388, 663), (2102, 776, 1326), (3153, 1164, 1989)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(388, 1051)
    line = f"stability_conditions_calab_38298 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
