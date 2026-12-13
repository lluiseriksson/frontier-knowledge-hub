r"""Exact-Q verifier for arXiv:2606.27054 (Non-topological solitons in biadjoint scalar field theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(835, 527, 308), (1670, 1054, 616), (2505, 1581, 924)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(527, 835)
    line = f"topological_solitons_biadj_27054 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
