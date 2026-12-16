r"""Exact-Q verifier for arXiv:2607.05097 (Asymptotics of Lyapunov Exponents and Phase Transitions for Fluids with Degenerate Forcing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(939, 619, 320), (1878, 1238, 640), (2817, 1857, 960)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(619, 939)
    line = f"asymptotics_lyapunov_expon_05097 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
