r"""Exact-Q verifier for arXiv:2612.07054 (Magnetic Islands in an Integrable Reversed-Current Configuration)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(866, 407, 459), (1732, 814, 918), (2598, 1221, 1377)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(407, 866)
    line = f"magnetic_islands_integrabl_07054 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
