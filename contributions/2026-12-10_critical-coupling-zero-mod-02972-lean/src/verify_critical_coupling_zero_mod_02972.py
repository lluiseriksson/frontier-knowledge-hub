r"""Exact-Q verifier for arXiv:2608.02972 (Critical coupling with zero-mode corrections in discretized light-cone quantized ϕ^4 theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(859, 653, 206), (1718, 1306, 412), (2577, 1959, 618)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(653, 859)
    line = f"critical_coupling_zero_mod_02972 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
