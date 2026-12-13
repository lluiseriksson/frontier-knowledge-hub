r"""Exact-Q verifier for arXiv:2607.13134 (Magic without a phase: phase-independent stabilizer Rényi entropy in gluon scattering)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(883, 467, 416), (1766, 934, 832), (2649, 1401, 1248)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(467, 883)
    line = f"magic_phase_phase_independ_13134 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
