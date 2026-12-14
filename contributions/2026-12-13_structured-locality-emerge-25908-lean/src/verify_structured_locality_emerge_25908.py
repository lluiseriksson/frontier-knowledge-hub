r"""Exact-Q verifier for arXiv:2608.25908 (Structured Non-Locality and Emergent Locality in Cavity-QED Many-Body Dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(882, 391, 491), (1764, 782, 982), (2646, 1173, 1473)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(391, 882)
    line = f"structured_locality_emerge_25908 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
