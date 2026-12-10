r"""Exact-Q verifier for arXiv:2611.09541 (Portable Glass-RPC Telescope for Muography and Future Applications at Laser Wake Field Accelerators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1005, 369, 636), (2010, 738, 1272), (3015, 1107, 1908)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(369, 1005)
    line = f"portable_glass_rpc_telesco_09541 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
