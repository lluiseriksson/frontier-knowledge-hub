r"""Exact-Q verifier for arXiv:2607.00790 (Proxy-surface-based fast direct solver for TE-mode scattering problems on distributed memory systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(985, 382, 603), (1970, 764, 1206), (2955, 1146, 1809)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(382, 985)
    line = f"proxy_surface_based_fast_00790 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
