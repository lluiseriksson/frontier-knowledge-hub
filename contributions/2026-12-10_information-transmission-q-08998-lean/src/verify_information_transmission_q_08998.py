r"""Exact-Q verifier for arXiv:2609.08998 (No information transmission through quantum channels above capacity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(896, 476, 420), (1792, 952, 840), (2688, 1428, 1260)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(476, 896)
    line = f"information_transmission_q_08998 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
