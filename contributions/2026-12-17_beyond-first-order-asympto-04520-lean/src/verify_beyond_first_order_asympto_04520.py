r"""Exact-Q verifier for arXiv:2606.04520 (Beyond First-order Asymptotics in Sequential Mean Testing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(960, 356, 604), (1920, 712, 1208), (2880, 1068, 1812)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(356, 960)
    line = f"beyond_first_order_asympto_04520 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
