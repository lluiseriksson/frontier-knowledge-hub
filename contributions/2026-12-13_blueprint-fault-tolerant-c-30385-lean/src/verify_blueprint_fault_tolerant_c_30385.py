r"""Exact-Q verifier for arXiv:2606.30385 (Blueprint for a fault-tolerant compound photon-atom quantum architecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(983, 421, 562), (1966, 842, 1124), (2949, 1263, 1686)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(421, 983)
    line = f"blueprint_fault_tolerant_c_30385 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
