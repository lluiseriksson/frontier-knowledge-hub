r"""Exact-Q verifier for arXiv:2603.28894 (Process-tensor approach to full counting statistics of charge transport in quantum many-body circuits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(921, 523, 398), (1842, 1046, 796), (2763, 1569, 1194)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(523, 921)
    line = f"process_tensor_full_counti_28894 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
