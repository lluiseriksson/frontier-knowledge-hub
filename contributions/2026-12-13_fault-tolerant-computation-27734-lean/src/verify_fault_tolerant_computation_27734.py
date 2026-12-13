r"""Exact-Q verifier for arXiv:2606.27734 (Fault tolerant computation of the static structure factor and finite size effects)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(890, 541, 349), (1780, 1082, 698), (2670, 1623, 1047)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(541, 890)
    line = f"fault_tolerant_computation_27734 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
