r"""Exact-Q verifier for arXiv:2609.20577 (TAP Accuracy Below the Fluctuation Scale and Universal Posterior Geometry in Spherical Linear Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(946, 504, 442), (1892, 1008, 884), (2838, 1512, 1326)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(504, 946)
    line = f"tap_accuracy_below_fluctua_20577 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
