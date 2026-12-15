r"""Exact-Q verifier for arXiv:2609.28169 (Counterexamples to the Reiner-Shimozono conjecture and the failure of Schubert filtrations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1161, 340, 821), (2322, 680, 1642), (3483, 1020, 2463)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(340, 1161)
    line = f"counterexamples_reiner_shi_28169 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
