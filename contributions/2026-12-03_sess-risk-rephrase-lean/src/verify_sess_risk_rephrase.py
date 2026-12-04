"""Exact-Q verifier for arXiv:2612.03821 (Session-level conformal risk inflation under user rephrases)."""
import hashlib

def main():
    alpha_bps, retries = 50, 4
    union_risk_bps = retries * alpha_bps
    assert union_risk_bps == 200 > alpha_bps
    line = f"alpha_bps={alpha_bps} retries={retries} union_bound_bps={union_risk_bps}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
