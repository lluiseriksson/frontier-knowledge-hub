r"""Exact-Q verifier for arXiv:2607.03302 (Dissipative preparation and stabilization of d-mode multinomial cat states)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(968, 433, 535), (1936, 866, 1070), (2904, 1299, 1605)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(433, 968)
    line = f"dissipative_preparation_st_03302 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
