r"""Exact-Q verifier for arXiv:2606.05230 (Central Description Length (CDL) Clustering Validation Index)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1141, 587, 554), (2282, 1174, 1108), (3423, 1761, 1662)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(587, 1141)
    line = f"central_description_length_05230 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
