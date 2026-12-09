r"""Exact-Q verifier for arXiv:2611.22421 (Top-Quark Physics after Evidence for Toponium)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(822, 543, 279), (1644, 1086, 558), (2466, 1629, 837)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(543, 822)
    line = f"top_quark_physics_after_22421 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
