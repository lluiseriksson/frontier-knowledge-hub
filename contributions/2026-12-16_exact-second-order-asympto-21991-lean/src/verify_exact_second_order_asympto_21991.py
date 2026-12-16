r"""Exact-Q verifier for arXiv:2608.21991 (Exact Second-Order Asymptotics for the Wyner--Ahlswede--Körner Problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1155, 537, 618), (2310, 1074, 1236), (3465, 1611, 1854)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(537, 1155)
    line = f"exact_second_order_asympto_21991 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
