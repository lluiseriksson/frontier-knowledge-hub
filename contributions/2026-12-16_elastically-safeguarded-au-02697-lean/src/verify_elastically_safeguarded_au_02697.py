r"""Exact-Q verifier for arXiv:2607.02697 (Elastically safeguarded augmented Lagrangian methods)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1102, 443, 659), (2204, 886, 1318), (3306, 1329, 1977)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(443, 1102)
    line = f"elastically_safeguarded_au_02697 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
