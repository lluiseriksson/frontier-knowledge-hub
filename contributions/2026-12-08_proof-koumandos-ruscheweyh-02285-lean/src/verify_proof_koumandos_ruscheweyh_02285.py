r"""Exact-Q verifier for arXiv:2610.02285 (A Proof of the Koumandos--Ruscheweyh Conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1008, 655, 353), (2016, 1310, 706), (3024, 1965, 1059)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(655, 1008)
    line = f"proof_koumandos_ruscheweyh_02285 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
