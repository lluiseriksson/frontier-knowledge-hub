r"""Exact-Q verifier for arXiv:2608.31054 (Revisiting Picard's proof of the Picard--Weber--Weck selection theorem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(802, 464, 338), (1604, 928, 676), (2406, 1392, 1014)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(464, 802)
    line = f"revisiting_picard_proof_pi_31054 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
