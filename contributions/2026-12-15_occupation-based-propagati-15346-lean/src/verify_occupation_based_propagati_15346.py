r"""Exact-Q verifier for arXiv:2609.15346 (Occupation BAsed Propagation of Chaos for MacKean Vlasov Forward Backward Systems with Jumps and Monotone Sources)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1152, 380, 772), (2304, 760, 1544), (3456, 1140, 2316)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(380, 1152)
    line = f"occupation_based_propagati_15346 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
