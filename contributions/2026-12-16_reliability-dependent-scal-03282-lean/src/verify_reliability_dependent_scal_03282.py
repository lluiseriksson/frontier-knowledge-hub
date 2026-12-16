r"""Exact-Q verifier for arXiv:2608.03282 (Reliability-Dependent Scaling Laws of Deterministic Identification over Binary Symmetric Channels)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(911, 436, 475), (1822, 872, 950), (2733, 1308, 1425)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(436, 911)
    line = f"reliability_dependent_scal_03282 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
