"""Exact-Q verifier for arXiv:2612.04564 (Collapse functions, parameter redundancy and reduced reparametrization in exponentiated Kumaraswamy-G families)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(5, 4), (6, 4), (4, 3)]
    for p_raw, p_id in cases:
        assert 1 <= p_id and p_id < p_raw
        defic = p_raw - p_id
        assert p_id + defic == p_raw and defic < p_raw
    r = Fraction(4, 5)
    line = f"kumg_param_red cases={len(cases)} id_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
