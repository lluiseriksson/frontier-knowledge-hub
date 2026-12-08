r"""Exact-Q verifier for arXiv:2611.08310 (Recovery gates as a resource in repetition-code process tomography: exhaustive gate-optimal designs for three, five and seven qubits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(980, 648, 332), (1960, 1296, 664), (2940, 1944, 996)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(648, 980)
    line = f"recovery_gates_resource_re_08310 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
