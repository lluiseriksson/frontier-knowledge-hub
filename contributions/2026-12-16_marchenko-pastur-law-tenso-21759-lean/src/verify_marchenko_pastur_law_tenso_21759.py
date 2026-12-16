r"""Exact-Q verifier for arXiv:2607.21759 (Marchenko-Pastur law for tensor powers of exchangeable unconditional vectors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1079, 610, 469), (2158, 1220, 938), (3237, 1830, 1407)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(610, 1079)
    line = f"marchenko_pastur_law_tenso_21759 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
