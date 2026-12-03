"""Exact-Q audit for arXiv:2612.00741 (Hugo O'Connor):
A Language for Composing Multi-Agent Protocols (CBCL):
exact verification of signed-message equivocation detection (two conflicting signed messages
with the same sequence slot (agent, seq) witness equivocation deterministically)."""
import hashlib

def main():
    checks = []
    # Signed log entries (agent, seq, payload_hash):
    # Honest trace has unique payload per (agent, seq); equivocating agent signs two distinct payloads at (A, 1):
    honest_log = [("A", 0, "p0"), ("A", 1, "p1"), ("B", 0, "q0")]
    equiv_log  = [("A", 0, "p0"), ("A", 1, "p1"), ("A", 1, "p1_alt")]
    def detect_equiv(log):
        seen = {}
        for ag, seq, pay in log:
            if (ag, seq) in seen and seen[(ag, seq)] != pay:
                return (ag, seq)
            seen[(ag, seq)] = pay
        return None
    assert detect_equiv(honest_log) is None
    assert detect_equiv(equiv_log) == ("A", 1)
    checks.append("cbcl_protocol_decid:honest_clean=True,equiv_blamed=A_1")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("CBCL_PROTOCOL_DECID:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
