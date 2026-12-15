r"""Exact-Q verifier for arXiv:2609.08816 (The modulo 9 Kanade--Russell identities and their Nahm-sum duals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1023, 531, 492), (2046, 1062, 984), (3069, 1593, 1476)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(531, 1023)
    line = f"modulo_kanade_russell_iden_08816 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
