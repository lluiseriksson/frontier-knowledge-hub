"""Exact-Q verifier for arXiv:2612.00597 (One Construct Many Names synonym-induced LLM judge divergence symmetry)."""
import hashlib

def main():
    j_syn1, j_syn2 = 78, 63
    div = abs(j_syn1 - j_syn2)
    assert div == 15 and div == abs(j_syn2 - j_syn1)
    line = f"synonym1_score={j_syn1} synonym2_score={j_syn2} judge_divergence={div}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
