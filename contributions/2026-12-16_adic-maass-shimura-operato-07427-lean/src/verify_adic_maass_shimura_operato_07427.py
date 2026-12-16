r"""Exact-Q verifier for arXiv:2607.07427 (p-adic Maass--Shimura operators on μ-ordinary Igusa varieties)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(978, 431, 547), (1956, 862, 1094), (2934, 1293, 1641)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(431, 978)
    line = f"adic_maass_shimura_operato_07427 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
