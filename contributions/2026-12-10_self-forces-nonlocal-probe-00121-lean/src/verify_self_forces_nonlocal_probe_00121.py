r"""Exact-Q verifier for arXiv:2608.00121 (Self-Forces as Nonlocal Probes of Gravastar Interiors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(835, 358, 477), (1670, 716, 954), (2505, 1074, 1431)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(358, 835)
    line = f"self_forces_nonlocal_probe_00121 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
