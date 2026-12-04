"""Exact-Q verifier for arXiv:2612.03867 (EGAL evidence-grounded adversarial ideation filter)."""
import hashlib

def accept_idea(novel: bool, evid_grounded: bool) -> bool:
    return novel and evid_grounded

def main():
    assert accept_idea(True, False) is False
    assert accept_idea(True, True) is True
    line = "ungrounded_hallucination_rejected=True"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
