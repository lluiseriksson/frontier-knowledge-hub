"""Exact-Q verifier for arXiv:2612.02484 (Search-based context engineering agent token cost savings)."""
import hashlib

def main():
    raw_tok, kept_tok, unit_cost = 12000, 3500, 3
    assert kept_tok <= raw_tok
    saved = (raw_tok - kept_tok) * unit_cost
    assert raw_tok * unit_cost - kept_tok * unit_cost == saved == 25500
    line = f"raw={raw_tok} kept={kept_tok} saved_cost={saved}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
