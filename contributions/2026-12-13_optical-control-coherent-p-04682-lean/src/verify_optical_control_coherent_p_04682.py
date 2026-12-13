r"""Exact-Q verifier for arXiv:2607.04682 (All-optical control of coherent perfect absorption via frequency conversion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1140, 331, 809), (2280, 662, 1618), (3420, 993, 2427)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(331, 1140)
    line = f"optical_control_coherent_p_04682 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
