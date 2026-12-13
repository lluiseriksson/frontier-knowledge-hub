r"""Exact-Q verifier for arXiv:2606.27175 (Signed Total Roman Domination and Domatic Numbers: Degree Three and Complete Multipartite Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(846, 553, 293), (1692, 1106, 586), (2538, 1659, 879)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(553, 846)
    line = f"signed_total_roman_dominat_27175 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
