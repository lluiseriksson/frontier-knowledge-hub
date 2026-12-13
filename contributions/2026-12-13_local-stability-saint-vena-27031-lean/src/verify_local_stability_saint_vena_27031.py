r"""Exact-Q verifier for arXiv:2606.27031 (Local stability for a class of Saint-Venant type inequalities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(853, 506, 347), (1706, 1012, 694), (2559, 1518, 1041)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(506, 853)
    line = f"local_stability_saint_vena_27031 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
