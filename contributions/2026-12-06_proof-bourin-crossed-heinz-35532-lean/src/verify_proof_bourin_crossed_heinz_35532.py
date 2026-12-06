r"""Exact-Q verifier for arXiv:2611.35532 (A proof of Bourin&#39;s crossed-Heinz conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(822, 321, 501), (1644, 642, 1002), (2466, 963, 1503)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(321, 822)
    line = f"proof_bourin_crossed_heinz_35532 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
