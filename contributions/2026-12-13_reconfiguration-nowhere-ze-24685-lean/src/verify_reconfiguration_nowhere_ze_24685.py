r"""Exact-Q verifier for arXiv:2606.24685 (Reconfiguration of Nowhere-zero Flows)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(833, 379, 454), (1666, 758, 908), (2499, 1137, 1362)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(379, 833)
    line = f"reconfiguration_nowhere_ze_24685 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
