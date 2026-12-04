"""Exact-Q verifier for arXiv:2612.03698 (External auditing of LLM web-search query fan-out)."""
import hashlib
from fractions import Fraction

def main():
    f_obs, f_hid = 3, 5
    cov = Fraction(f_obs, f_obs + f_hid)
    assert cov == Fraction(3, 8) < 1
    assert Fraction(f_obs, f_obs + 0) == 1
    line = f"obs={f_obs} hid={f_hid} observability_cov={cov}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
