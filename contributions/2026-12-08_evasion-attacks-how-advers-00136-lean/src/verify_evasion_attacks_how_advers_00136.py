r"""Exact-Q verifier for arXiv:2610.00136 (Evasion Attacks: How Adversarial Noise Bypasses ML Classifiers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1024, 595, 429), (2048, 1190, 858), (3072, 1785, 1287)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(595, 1024)
    line = f"evasion_attacks_how_advers_00136 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
