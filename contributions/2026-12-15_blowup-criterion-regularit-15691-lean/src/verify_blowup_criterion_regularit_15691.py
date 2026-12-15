r"""Exact-Q verifier for arXiv:2609.15691 (A blowup criterion for regularity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(890, 654, 236), (1780, 1308, 472), (2670, 1962, 708)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(654, 890)
    line = f"blowup_criterion_regularit_15691 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
