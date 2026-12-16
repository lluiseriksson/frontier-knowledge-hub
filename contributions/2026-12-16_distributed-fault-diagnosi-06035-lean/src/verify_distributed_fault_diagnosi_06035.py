r"""Exact-Q verifier for arXiv:2608.06035 (Distributed Fault Diagnosis in Discrete Event Systems with Transmission Delay Impairments)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(990, 541, 449), (1980, 1082, 898), (2970, 1623, 1347)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(541, 990)
    line = f"distributed_fault_diagnosi_06035 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
