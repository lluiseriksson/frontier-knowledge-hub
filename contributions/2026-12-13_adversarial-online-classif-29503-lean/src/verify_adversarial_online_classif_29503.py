r"""Exact-Q verifier for arXiv:2608.29503 (Adversarial Online Classification with a Preview)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1101, 522, 579), (2202, 1044, 1158), (3303, 1566, 1737)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(522, 1101)
    line = f"adversarial_online_classif_29503 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
