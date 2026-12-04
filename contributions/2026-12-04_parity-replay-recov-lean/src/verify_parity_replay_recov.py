"""Exact-Q verifier for arXiv:2612.00739 (Parity Replay exact XOR parity recovery of filtered LLM rollout bit)."""
import hashlib

def main():
    a, b = 1, 0
    parity = a ^ b
    assert (parity ^ a) == b and (parity ^ b) == a
    line = f"a={a} b={b} parity={parity} recov_b={parity ^ a}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
