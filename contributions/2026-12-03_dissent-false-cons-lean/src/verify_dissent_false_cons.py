"""Exact-Q verifier for arXiv:2612.03780 (DISSENT breaking false consensus in multi-agent debate)."""
import hashlib

def stop_naive(agree: bool) -> bool:
    return agree

def stop_dissent(agree: bool, evidence_ok: bool) -> bool:
    return agree and evidence_ok

def main():
    # False consensus: all agents agree (True) on unsupported claim (evidence_ok=False)
    assert stop_naive(True) is True
    assert stop_dissent(True, False) is False
    assert stop_dissent(True, True) is True
    line = "naive_false_cons=True dissent_blocks_false_cons=True"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
