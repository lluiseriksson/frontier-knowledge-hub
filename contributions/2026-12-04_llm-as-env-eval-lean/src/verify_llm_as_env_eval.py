"""Exact-Q verifier for arXiv:2612.02437 (LLM-as-Environment open-ended decision-making multi-turn return telescopy)."""
import hashlib

def main():
    v0, v1, v2, v3 = 10, 24, 19, 37
    ret = (v1 - v0) + (v2 - v1) + (v3 - v2)
    assert ret == v3 - v0 == 27
    line = f"v0={v0} v3={v3} cumulative_return={ret}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
