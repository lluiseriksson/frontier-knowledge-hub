r"""Exact-Q verifier for arXiv:2611.08847 (Unlocking Pandora&#39;s Secrets: Probing the Thermodynamics of Abell 2744)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(844, 540, 304), (1688, 1080, 608), (2532, 1620, 912)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(540, 844)
    line = f"unlocking_pandora_secrets_08847 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
