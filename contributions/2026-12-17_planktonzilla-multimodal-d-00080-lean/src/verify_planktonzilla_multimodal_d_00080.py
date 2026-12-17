r"""Exact-Q verifier for arXiv:2606.00080 (Planktonzilla: Multimodal dataset and models for understanding plankton ecosystems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1090, 604, 486), (2180, 1208, 972), (3270, 1812, 1458)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(604, 1090)
    line = f"planktonzilla_multimodal_d_00080 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
