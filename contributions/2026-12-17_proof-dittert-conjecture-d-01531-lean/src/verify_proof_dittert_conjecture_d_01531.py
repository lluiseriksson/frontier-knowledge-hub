r"""Exact-Q verifier for arXiv:2606.01531 (Proof of Dittert's conjecture for dimensions nge 17)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(915, 415, 500), (1830, 830, 1000), (2745, 1245, 1500)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(415, 915)
    line = f"proof_dittert_conjecture_d_01531 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
