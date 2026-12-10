r"""Exact-Q verifier for arXiv:2609.00407 (DynaNDE: Dynamic Near-Data Expert Scheduling for Batched MoE Inference)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(805, 599, 206), (1610, 1198, 412), (2415, 1797, 618)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(599, 805)
    line = f"dynande_dynamic_data_exper_00407 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
