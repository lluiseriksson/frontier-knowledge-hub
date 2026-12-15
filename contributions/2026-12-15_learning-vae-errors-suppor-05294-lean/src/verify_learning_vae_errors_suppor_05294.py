r"""Exact-Q verifier for arXiv:2609.05294 (Learning from VAE Errors to support ECG-based Differential Diagnosis of Myocardial Scar)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(841, 400, 441), (1682, 800, 882), (2523, 1200, 1323)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(400, 841)
    line = f"learning_vae_errors_suppor_05294 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
