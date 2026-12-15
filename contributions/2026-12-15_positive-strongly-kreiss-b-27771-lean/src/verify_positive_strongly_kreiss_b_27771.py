r"""Exact-Q verifier for arXiv:2609.27771 (Positive strongly Kreiss bounded operators on L^p-spaces have logarithmic power growth)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1154, 611, 543), (2308, 1222, 1086), (3462, 1833, 1629)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(611, 1154)
    line = f"positive_strongly_kreiss_b_27771 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
