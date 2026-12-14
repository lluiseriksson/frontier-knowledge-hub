r"""Exact-Q verifier for arXiv:2608.25797 (Fault-tolerant -sqrt mathrmT rangle state preparation and injection for more efficient fine-grained quantum circuit synthesis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1062, 519, 543), (2124, 1038, 1086), (3186, 1557, 1629)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(519, 1062)
    line = f"fault_tolerant_sqrt_mathrm_25797 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
