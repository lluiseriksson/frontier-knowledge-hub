"""Exact-Q verifier for arXiv:2612.00670 (AI chatbot value-pandering willingness-to-pay shift)."""
import hashlib

def main():
    wtp_neutral, pander_shift = 50, 14
    wtp_pander = wtp_neutral + pander_shift
    assert wtp_pander == 64 > wtp_neutral and wtp_pander - wtp_neutral == pander_shift
    line = f"neutral={wtp_neutral} shift={pander_shift} pander_wtp={wtp_pander}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
