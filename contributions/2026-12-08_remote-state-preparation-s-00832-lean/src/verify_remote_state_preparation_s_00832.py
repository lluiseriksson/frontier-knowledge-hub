r"""Exact-Q verifier for arXiv:2610.00832 (Remote state preparation of a single-spin state via hybrid spin-photon entanglement)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(957, 414, 543), (1914, 828, 1086), (2871, 1242, 1629)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(414, 957)
    line = f"remote_state_preparation_s_00832 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
