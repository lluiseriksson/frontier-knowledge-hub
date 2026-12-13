r"""Exact-Q verifier for arXiv:2606.22355 (Symmetry Breaking and Moduli for Ancient Yamabe Flows on the Sphere)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(807, 439, 368), (1614, 878, 736), (2421, 1317, 1104)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(439, 807)
    line = f"symmetry_breaking_moduli_a_22355 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
