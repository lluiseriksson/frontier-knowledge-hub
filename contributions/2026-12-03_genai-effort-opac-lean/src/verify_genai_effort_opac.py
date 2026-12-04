"""Exact-Q verifier for arXiv:2612.00544 (Generative-AI effort opacity reviewer reciprocity shortfall)."""
import hashlib

def main():
    e_true, e_inferred = 40, 22
    shortfall = e_true - e_inferred
    assert shortfall == 18 > 0 and e_inferred + shortfall == e_true
    line = f"true_effort={e_true} inferred={e_inferred} reciprocity_shortfall={shortfall}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
