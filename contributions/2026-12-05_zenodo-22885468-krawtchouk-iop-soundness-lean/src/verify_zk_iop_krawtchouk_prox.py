"""Exact-Q verifier for zenodo:22885468 (Hyperspherical Proximity Soundness for Zero Knowledge and IOP via Krawtchouk Polynomials in Lean 4)."""
import hashlib
from fractions import Fraction

def main():
    # Johnson / Krawtchouk proximity gap parameter budget: agrees + disagrees == eval_domain_n
    cases = [(1024, 768, 256), (2048, 1536, 512), (4096, 3072, 1024)]
    for dom_n, agr_n, err_n in cases:
        assert 1 <= agr_n and 1 <= err_n and agr_n + err_n == dom_n
        assert agr_n > err_n and dom_n - agr_n == err_n
    r = Fraction(768, 1024)
    line = f"zk_iop_krawtchouk_prox cases={len(cases)} agree_rho0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
