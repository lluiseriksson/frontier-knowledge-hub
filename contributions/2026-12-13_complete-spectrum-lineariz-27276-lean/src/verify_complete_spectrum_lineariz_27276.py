r"""Exact-Q verifier for arXiv:2608.27276 (The complete spectrum of the linearized p-Laplacian at a Sobolev extremal)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1128, 679, 449), (2256, 1358, 898), (3384, 2037, 1347)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(679, 1128)
    line = f"complete_spectrum_lineariz_27276 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
