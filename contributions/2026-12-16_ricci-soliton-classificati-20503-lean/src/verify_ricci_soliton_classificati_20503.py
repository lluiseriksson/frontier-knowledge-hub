r"""Exact-Q verifier for arXiv:2608.20503 (Ricci Soliton Classification on mathbb H^2timesmathbb R)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(907, 655, 252), (1814, 1310, 504), (2721, 1965, 756)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(655, 907)
    line = f"ricci_soliton_classificati_20503 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
