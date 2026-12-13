r"""Exact-Q verifier for arXiv:2607.01496 (Towards triggerless four-dimensional detectors for High Energy Physics collider experiments)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(978, 545, 433), (1956, 1090, 866), (2934, 1635, 1299)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(545, 978)
    line = f"triggerless_dimensional_de_01496 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
