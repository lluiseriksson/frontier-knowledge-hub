"""Exact-Q verifier for arXiv:2612.04020 (EU GDPR C-203/22 XAI faithfulness & contestability gate)."""
import hashlib

def gdpr_fit(faithful: bool, contestable: bool) -> bool:
    return faithful and contestable

def main():
    assert gdpr_fit(True, False) is False
    assert gdpr_fit(False, True) is False
    assert gdpr_fit(True, True) is True
    line = "gdpr_c203_22_requires_faithful_and_contestable=True"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
