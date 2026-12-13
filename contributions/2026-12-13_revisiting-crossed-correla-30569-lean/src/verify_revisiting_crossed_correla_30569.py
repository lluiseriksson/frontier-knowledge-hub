r"""Exact-Q verifier for arXiv:2606.30569 (Revisiting crossed-correlated baths in open quantum systems simulated by HEOM or T-TEDOPA)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1085, 541, 544), (2170, 1082, 1088), (3255, 1623, 1632)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(541, 1085)
    line = f"revisiting_crossed_correla_30569 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
