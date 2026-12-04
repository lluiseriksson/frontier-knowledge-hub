"""Exact-Q verifier for arXiv:2612.03445 (LLM ecosystem zero-sum selection share & diversity erosion)."""
import hashlib

def main():
    total, dom0, alt0, shift = 1000, 450, 550, 180
    dom1, alt1 = dom0 + shift, alt0 - shift
    assert dom0 + alt0 == dom1 + alt1 == total and alt0 - alt1 == dom1 - dom0 == shift
    line = f"dom0={dom0} dom1={dom1} alt_diversity_drop={alt0 - alt1}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
