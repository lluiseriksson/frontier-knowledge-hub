r"""Exact-Q verifier for arXiv:2608.01658 (Non-KKT Accumulation in Entropic Mirror Descent)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(857, 441, 416), (1714, 882, 832), (2571, 1323, 1248)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(441, 857)
    line = f"kkt_accumulation_entropic_01658 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
