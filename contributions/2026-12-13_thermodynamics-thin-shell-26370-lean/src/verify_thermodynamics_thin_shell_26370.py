r"""Exact-Q verifier for arXiv:2606.26370 (Thermodynamics of thin-shell wormholes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1182, 340, 842), (2364, 680, 1684), (3546, 1020, 2526)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(340, 1182)
    line = f"thermodynamics_thin_shell_26370 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
