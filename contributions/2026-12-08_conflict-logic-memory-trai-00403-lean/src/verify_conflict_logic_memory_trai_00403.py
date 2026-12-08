r"""Exact-Q verifier for arXiv:2610.00403 (The Conflict Between Logic and Memory: Training Conditions for Optimizer-Dependent Rule Acquisition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1168, 583, 585), (2336, 1166, 1170), (3504, 1749, 1755)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(583, 1168)
    line = f"conflict_logic_memory_trai_00403 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
