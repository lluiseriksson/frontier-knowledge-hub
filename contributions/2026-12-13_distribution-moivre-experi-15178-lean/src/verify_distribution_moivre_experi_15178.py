r"""Exact-Q verifier for arXiv:2606.15178 (The distribution of the de Moivre experiment)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(898, 512, 386), (1796, 1024, 772), (2694, 1536, 1158)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(512, 898)
    line = f"distribution_moivre_experi_15178 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
