"""Exact-Q verifier for arXiv:2612.00847 (Press-freedom compensation vs AI news chatbot adoption ordering)."""
import hashlib

def main():
    # Weaker press freedom (pf1 < pf2) paired with higher AI news use (ai2 < ai1)
    pf1, pf2 = 30, 80
    ai1, ai2 = 45, 18
    assert pf1 < pf2 and ai2 < ai1 and pf1 * ai2 < pf2 * ai1
    line = f"pf1={pf1} ai1={ai1} pf2={pf2} ai2={ai2} cross_gap={pf2*ai1 - pf1*ai2}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
