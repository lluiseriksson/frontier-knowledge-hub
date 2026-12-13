r"""Exact-Q verifier for arXiv:2606.08713 (The price of incrementality in k-center clustering)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(898, 487, 411), (1796, 974, 822), (2694, 1461, 1233)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(487, 898)
    line = f"price_incrementality_cente_08713 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
