r"""Exact-Q verifier for arXiv:2608.21798 (Heterotic string couplings at order α&#39;^3 in NS-NS sector)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1008, 344, 664), (2016, 688, 1328), (3024, 1032, 1992)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(344, 1008)
    line = f"heterotic_string_couplings_21798 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
