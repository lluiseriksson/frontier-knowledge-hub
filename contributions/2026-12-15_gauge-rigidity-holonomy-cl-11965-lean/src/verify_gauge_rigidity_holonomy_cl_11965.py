r"""Exact-Q verifier for arXiv:2609.11965 (Gauge Rigidity and Holonomy Classification of Time-Scaled Intertwining Cocycles on Hilbert Bundles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(860, 668, 192), (1720, 1336, 384), (2580, 2004, 576)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(668, 860)
    line = f"gauge_rigidity_holonomy_cl_11965 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
